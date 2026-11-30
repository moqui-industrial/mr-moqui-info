// UNEXECUTED PROPOSAL. Isolated review DB only; adapt into the serialized CommonsClientFixtures append.
// Mirrors CommsModeration.spec.js, adding a plain internal nonmoderator and a second held post.
// The four actors reuse Joe's local demo credential hash. No credential or bearer token is returned/logged.
;(() => {
    const S = "mantle.public.SiteServices."
    const F = "mantle.forum.ForumServices."
    const B = "ironstone.comms.ModerationServices."
    const siteName = "UIReview Wave7 moderation"
    const actors = [
        {key: "moderator", id: "BOSS_UI_W7_MOD", username: "wave7.moderator", name: "Wave7 Internal Moderator", groups: ["BOSS_USERS", "BOSS_PROJECT_TEAM"], role: "member"},
        {key: "nonmoderator", id: "BOSS_UI_W7_NONMOD", username: "wave7.member", name: "Wave7 Internal Member", groups: ["BOSS_USERS"], role: "member"},
        {key: "author", id: "BOSS_UI_W7_AUTHOR", username: "wave7.author", name: "Wave7 Public Author", groups: [], role: "member"},
        {key: "publicModerator", id: "BOSS_UI_W7_PUBLICMOD", username: "wave7.publicmod", name: "Wave7 Public Moderator", groups: [], role: "moderator"}
    ]
    const priorUsername = ec.user.userAccount?.username || "john.doe"
    const wasDisabled = ec.artifactExecution.disableAuthz()
    const one = (entity, fields) => ec.entity.find(entity).condition(fields).one()
    const create = (entity, fields) => {
        const row = ec.entity.makeValue(entity)
        row.setFields(fields, true, null, null)
        row.create()
    }
    const call = (name, params) => {
        const out = ec.service.sync().name(name).parameters(params || {}).call() || {}
        if (ec.message.hasError()) throw new Error(name + ": " + ec.message.getErrorsString())
        return out
    }
    const run = (name, input) => call(name, {input}).result
    const as = (username, work) => {
        ec.user.internalLoginUser(username)
        try { return work() } finally { ec.user.internalLoginUser("john.doe") }
    }
    try {
        ec.user.internalLoginUser("john.doe")
        // One-shot guard: abort before writes on rerun/partial setup; never replace reviewed decisions.
        if (one("mantle.public.PublicSite", {name: siteName})) throw new Error("Wave7 site already exists; inspect its manifest instead of rerunning")
        for (const actor of actors) {
            if (one("moqui.security.UserAccount", {username: actor.username}) || one("mantle.party.Party", {partyId: actor.id}))
                throw new Error("Wave7 actor already exists: " + actor.username)
        }
        const demo = one("moqui.security.UserAccount", {userId: "ORG_ZIZI_JD"})
        if (!demo?.currentPassword) throw new Error("Joe's local demo credential fixture is required")
        const at = Date.now()
        const ownerPartyId = ec.user.userAccount.partyId
        const siteId = run(S + "create#Site", {name: siteName, ownerPartyId}).siteId
        run(S + "update#Site", {siteId, state: "published", expectedRevision: 1})
        run(S + "store#Mounts", {siteId, expectedRevision: 2,
            hosts: [{hostname: "wave7-forum.localhost", canonical: true}],
            mounts: [{app: "forum", pathPrefix: "/forum"}, {app: "account", pathPrefix: "/account"}, {app: "members", pathPrefix: "/members"}]})
        const categoryId = run(F + "store#Category", {siteId, name: "UIReview Wave7 held questions", operationId: ec.user.randomString(32)}).contactListId
        run(F + "set#CategoryAccess", {siteId, contactListId: categoryId, visibility: "public", publicationState: "published", expectedRevision: 1, confirm: true})
        for (const actor of actors) {
            create("mantle.party.Party", {partyId: actor.id, partyTypeEnumId: "PtyPerson", disabled: "N"})
            create("mantle.party.Person", {partyId: actor.id, firstName: actor.name, lastName: "Review"})
            create("moqui.security.UserAccount", {userId: actor.id, username: actor.username, userFullName: actor.name,
                partyId: actor.id, emailAddress: actor.username + "@example.invalid", locale: "en_US", currencyUomId: "USD", timeZone: "America/Chicago",
                currentPassword: demo.currentPassword, passwordSalt: demo.passwordSalt, passwordHashType: demo.passwordHashType,
                passwordBase64: demo.passwordBase64, passwordSetDate: ec.user.nowTimestamp, requirePasswordChange: "N", disabled: "N", successiveFailedLogins: 0})
            for (const userGroupId of actor.groups)
                create("moqui.security.UserGroupMember", {userId: actor.id, userGroupId, fromDate: new Date(0)})
            create("mantle.public.PublicSiteParty", {siteId, partyId: actor.id, state: "active", role: actor.role, joinedAt: at, revision: 1})
            create("mantle.public.PublicSiteProfile", {siteId, partyId: actor.id, handle: "w7-" + actor.key.toLowerCase(), displayName: actor.name,
                discoverability: "members", revision: 1})
            create("mantle.marketing.contact.ContactListParty", {contactListId: categoryId, partyId: actor.id,
                roleTypeId: actor.key === "moderator" ? "ListModerator" : null, statusId: "CLPT_ACCEPTED", fromDate: new Date(0)})
        }
        const author = actors.find(actor => actor.key === "author")
        const held = []
        for (const decision of ["approve", "refuse"]) {
            const posted = as(author.username, () => run(F + "publish#Post", {siteId, contactListId: categoryId,
                title: "UIReview Wave7 " + decision + " this question", body: "<p>Disposable " + decision + " review item.</p>", operationId: ec.user.randomString(32)}))
            if (posted.state !== "pending") throw new Error("Expected a held first-contribution post for " + decision)
            held.push({decision, rootCommEventId: posted.rootCommEventId})
        }
        const moderator = actors.find(actor => actor.key === "moderator")
        const scopes = as(moderator.username, () => call(B + "find#Scopes"))
        const scope = scopes.scopeList.find(item => item.siteId === siteId && item.contactListId === categoryId)?.key
        if (!scope) throw new Error("Internal moderator did not receive the prepared category scope")
        const reviews = as(moderator.username, () => call(B + "find#Reviews", {scope})).reviewList || []
        for (const item of held) {
            item.reviewId = reviews.find(review => review.targetId === item.rootCommEventId)?.reviewId
            if (!item.reviewId) throw new Error("Prepared post was not found in the internal review queue")
        }
        const nonmoderator = as("wave7.member", () => call(B + "find#Scopes"))
        const publicModerator = as("wave7.publicmod", () => call(B + "find#Scopes"))
        if (!nonmoderator.internal || nonmoderator.scopeList.length || publicModerator.internal || publicModerator.scopeList.length)
            throw new Error("Prepared moderator/nonmoderator/public-only isolation is incorrect")
        return {proposal: "Wave7 disposable moderation", siteId, categoryId, scope, held, publicHost: "wave7-forum.localhost", publicForumPath: "/forum",
            actors: actors.map(actor => ({username: actor.username, partyId: actor.id, groups: actor.groups, publicRole: actor.role})),
            queuePath: "/qapps/Comms/Moderation/Queue?scope=" + encodeURIComponent(scope),
            reviewPaths: held.map(item => "/qapps/Comms/Moderation/Review?siteId=" + encodeURIComponent(siteId) + "&reviewId=" + encodeURIComponent(item.reviewId) + "&scope=" + encodeURIComponent(scope))}
    } finally {
        ec.user.internalLoginUser(priorUsername)
        if (!wasDisabled) ec.artifactExecution.enableAuthz()
    }
})()
