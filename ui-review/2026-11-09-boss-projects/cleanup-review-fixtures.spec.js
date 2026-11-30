spec({setupSpec() { login("john.doe") }})
feature("end disposable review login keys and restore sharing overrides", {
    when() {
        const now = ec.user.nowTimestamp
        const active = () => ec.entity.find("moqui.security.UserLoginKey")
            .condition(ec.entity.conditionFactory.makeConditionDate("fromDate", "thruDate", now))
        ec.artifactExecution.disableAuthz()
        try {
            const ended = active().updateAll({thruDate: now})
            let removed = 0
            for (const [settingTypeEnumId, settingValue] of [["WstShareHours", "Y"], ["WstShareRepositories", "N"]]) {
                removed += ec.entity.find("mantle.work.effort.WorkEffortSetting").condition("workEffortId", "ACME")
                    .condition("settingTypeEnumId", settingTypeEnumId).condition("settingValue", settingValue).deleteAll()
            }
            const remainingFlags = ec.entity.find("mantle.work.effort.WorkEffortSetting").condition("workEffortId", "ACME")
                .condition("settingTypeEnumId", "in", ["WstShareHours", "WstShareRepositories"]).count()
            ec.logger.warn("Disposable Projects review cleanup: ended " + ended + " login keys; removed " + removed + " review sharing overrides")
            return {activeKeys: active().count(), remainingFlags}
        } finally { ec.artifactExecution.enableAuthz() }
    },
    then({activeKeys, remainingFlags}) {
        activeKeys == 0
        remainingFlags == 0
    }
})
