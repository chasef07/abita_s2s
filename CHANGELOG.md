# Changelog

## [0.36.1](https://github.com/chasef07/abita_s2s/compare/v0.36.0...v0.36.1) (2027-01-01)


### Bug Fixes

* **prompts:** sound natural on calls and require a read-back before booking ([#363](https://github.com/chasef07/abita_s2s/issues/363)) ([4c02e72](https://github.com/chasef07/abita_s2s/commit/4c02e7230f08106c31b3c06d79f9ad9936e2af51))

## [0.36.0](https://github.com/chasef07/abita_s2s/compare/v0.35.3...v0.36.0) (2027-01-01)


### Features

* **scheduling:** accept availability up to six weeks out ([#351](https://github.com/chasef07/abita_s2s/issues/351)) ([36c6ed5](https://github.com/chasef07/abita_s2s/commit/36c6ed5620fa39f96de6eaed2f5fee1048622f5a))

## [0.35.3](https://github.com/chasef07/abita_s2s/compare/v0.35.2...v0.35.3) (2026-12-27)


### Bug Fixes

* **prompts:** resume phone scheduling ([67e9db3](https://github.com/chasef07/abita_s2s/commit/67e9db303ceb7ea87431ad86f9ba51029b58d6f6))
* **prompts:** resume phone scheduling ([466ba97](https://github.com/chasef07/abita_s2s/commit/466ba97242ee3cf755fcd02f05b770eaa4e65a10))

## [0.35.2](https://github.com/chasef07/abita_s2s/compare/v0.35.1...v0.35.2) (2026-12-23)


### Bug Fixes

* **prompts:** make the scheduling pause override office knowledge ([fb747d6](https://github.com/chasef07/abita_s2s/commit/fb747d6973aa2eca672dde60d141e75f38698d6b))
* **prompts:** pause scheduling by phone and take priority callbacks ([4f70a52](https://github.com/chasef07/abita_s2s/commit/4f70a52208e9bdd42738ad43856c07212fd90660))
* **prompts:** pause scheduling by phone and take priority callbacks ([b92eef3](https://github.com/chasef07/abita_s2s/commit/b92eef3ad2a18ba65847b0671d01f870a34e98e2))
* **prompts:** route late-arrival reschedules through the pause ([82b0876](https://github.com/chasef07/abita_s2s/commit/82b0876e7288237d7ea518e6ab4ac39afa965eb8))

## [0.35.1](https://github.com/chasef07/abita_s2s/compare/v0.35.0...v0.35.1) (2026-12-23)


### Bug Fixes

* **prompts:** restore the normal greeting and scheduling now the outage is over ([db7b786](https://github.com/chasef07/abita_s2s/commit/db7b78627850af4e5693c1e676e73928d2bfe683))
* **prompts:** restore the normal greeting and scheduling now the outage is over ([ec74d42](https://github.com/chasef07/abita_s2s/commit/ec74d429d33d1a7cfc354e26b5020f494ca0704e))

## [0.35.0](https://github.com/chasef07/abita_s2s/compare/v0.34.0...v0.35.0) (2026-12-22)


### Features

* **voice:** switch to the marin voice ([#355](https://github.com/chasef07/abita_s2s/issues/355)) ([ea6a58e](https://github.com/chasef07/abita_s2s/commit/ea6a58ec77d442d180465ae6105887f154c2f612))

## [0.34.0](https://github.com/chasef07/abita_s2s/compare/v0.33.10...v0.34.0) (2026-12-22)


### Features

* **voice:** run gpt-live-1.2 with the luciernaga voice ([#354](https://github.com/chasef07/abita_s2s/issues/354)) ([2281521](https://github.com/chasef07/abita_s2s/commit/22815211831fa7478688e50773dd8055ce9f145a))


### Bug Fixes

* **prompts:** decline requests unrelated to the clinic or eye care ([#353](https://github.com/chasef07/abita_s2s/issues/353)) ([550b3f2](https://github.com/chasef07/abita_s2s/commit/550b3f26623c43946f79a4c991b2e6e6047571ec))
* **prompts:** reword stiff lines and ask for email on its own ([#349](https://github.com/chasef07/abita_s2s/issues/349)) ([540a738](https://github.com/chasef07/abita_s2s/commit/540a7385dba190f185ec0b96726e1dd0493c0f55))
* **prompts:** say "one moment" when a caller asks for a person ([#352](https://github.com/chasef07/abita_s2s/issues/352)) ([7b449c6](https://github.com/chasef07/abita_s2s/commit/7b449c689bb37cb90e08347072a28cfbeadf9226))

## [0.33.10](https://github.com/chasef07/abita_s2s/compare/v0.33.9...v0.33.10) (2026-12-21)


### Bug Fixes

* **prompts:** announce scheduling outage and route scheduling to priority callbacks ([f22e22d](https://github.com/chasef07/abita_s2s/commit/f22e22d961920e8409dbc73bf95ac4f9c20db46f))
* **prompts:** announce scheduling outage and route scheduling to priority callbacks ([068ec58](https://github.com/chasef07/abita_s2s/commit/068ec58dc74384e7aecf52f9a47abeb508ed9410))

## [0.33.9](https://github.com/chasef07/abita_s2s/compare/v0.33.8...v0.33.9) (2026-12-19)


### Bug Fixes

* **runtime:** shut down cleanly on early hangups and protect transfer announcements ([#339](https://github.com/chasef07/abita_s2s/issues/339)) ([0c3f894](https://github.com/chasef07/abita_s2s/commit/0c3f894382c8138592cb6074b03e205c78872819))

## [0.33.8](https://github.com/chasef07/abita_s2s/compare/v0.33.7...v0.33.8) (2026-12-18)


### Bug Fixes

* **greeting:** announce appointment system outage at call start ([#336](https://github.com/chasef07/abita_s2s/issues/336)) ([71de45f](https://github.com/chasef07/abita_s2s/commit/71de45f1384b6c953bc9e3c5da3dbdaf10139331))

## [0.33.7](https://github.com/chasef07/abita_s2s/compare/v0.33.6...v0.33.7) (2026-12-17)


### Bug Fixes

* **runtime:** guard away silence on leaving calls and simplify staging config ([#333](https://github.com/chasef07/abita_s2s/issues/333)) ([9be9dd6](https://github.com/chasef07/abita_s2s/commit/9be9dd6c6c8b93a5b2759da78be34d1a0d803360))

## [0.33.6](https://github.com/chasef07/abita_s2s/compare/v0.33.5...v0.33.6) (2026-12-17)


### Bug Fixes

* **evaluation:** replace Elephant juror with Liquid d1.3-ultra ([#332](https://github.com/chasef07/abita_s2s/issues/332)) ([8e968bf](https://github.com/chasef07/abita_s2s/commit/8e968bf15bb8a209bb00e2cb94b8e5ce38922185))
* **evaluation:** upgrade Jev juror to 1.16 ([#329](https://github.com/chasef07/abita_s2s/issues/329)) ([2e3a538](https://github.com/chasef07/abita_s2s/commit/2e3a538905ee34e9f13cb54ca784091078453ae5))

## [0.33.5](https://github.com/chasef07/abita_s2s/compare/v0.33.4...v0.33.5) (2026-12-16)


### Bug Fixes

* **evaluation:** seat Baseten elephant-1 and Perplexity pplx-decider-v1.3 jurors ([#326](https://github.com/chasef07/abita_s2s/issues/326)) ([f8d3846](https://github.com/chasef07/abita_s2s/commit/f8d3846aa95e2cd222b42f7aa1a6c58961470eaf))
* **observability:** label deployed traces as production ([#328](https://github.com/chasef07/abita_s2s/issues/328)) ([7599201](https://github.com/chasef07/abita_s2s/commit/75992017fc1a608e3d656841fc790843980346cc))

## [0.33.4](https://github.com/chasef07/abita_s2s/compare/v0.33.3...v0.33.4) (2026-12-15)


### Bug Fixes

* **prompts:** ask who referred a charted patient with no completed visit ([#324](https://github.com/chasef07/abita_s2s/issues/324)) ([911caf3](https://github.com/chasef07/abita_s2s/commit/911caf365ec54d063a642e25e4ee50fa102ece4d))

## [0.33.3](https://github.com/chasef07/abita_s2s/compare/v0.33.2...v0.33.3) (2026-12-14)


### Miscellaneous Chores

* release 0.33.3 ([bc494e2](https://github.com/chasef07/abita_s2s/commit/bc494e267da158d3655763aeab655837ca64393f))

## [0.33.2](https://github.com/chasef07/abita_s2s/compare/v0.33.1...v0.33.2) (2026-12-11)


### Miscellaneous Chores

* release 0.33.2 ([2aa7b0a](https://github.com/chasef07/abita_s2s/commit/2aa7b0af970c11b4a2d2339526e1181b6b48a6cf))

## [0.33.1](https://github.com/chasef07/abita_s2s/compare/v0.33.0...v0.33.1) (2026-12-07)


### Bug Fixes

* **scheduling:** refuse to book bad-debt patients and give the billing number ([#318](https://github.com/chasef07/abita_s2s/issues/318)) ([dcc4f57](https://github.com/chasef07/abita_s2s/commit/dcc4f57050da23ac267ddb609691997b5d216f84))

## [0.33.0](https://github.com/chasef07/abita_s2s/compare/v0.32.3...v0.33.0) (2026-12-02)


### Features

* **voice:** run GPT-Live through LiveKit Inference ([#316](https://github.com/chasef07/abita_s2s/issues/316)) ([8bcfb0c](https://github.com/chasef07/abita_s2s/commit/8bcfb0c3a3d0da6bca5ed98bd7b795624709e27d))

## [0.32.3](https://github.com/chasef07/abita_s2s/compare/v0.32.2...v0.32.3) (2026-11-27)


### Miscellaneous Chores

* release 0.32.3 ([e1e21d3](https://github.com/chasef07/abita_s2s/commit/e1e21d3f13f4bed001934011eccbb7fd3acc3bf2))

## [0.32.2](https://github.com/chasef07/abita_s2s/compare/v0.32.1...v0.32.2) (2026-11-25)


### Bug Fixes

* **voice:** greet every caller with one standard line so calls share the thinker's prompt cache ([#311](https://github.com/chasef07/abita_s2s/issues/311)) ([89924c7](https://github.com/chasef07/abita_s2s/commit/89924c72c096920037e47f1ff85fc84449aec6a3))

## [0.32.1](https://github.com/chasef07/abita_s2s/compare/v0.32.0...v0.32.1) (2026-11-24)


### Performance Improvements

* **thinker:** give the delegator the call date, not the minute, so calls share its prompt cache ([#309](https://github.com/chasef07/abita_s2s/issues/309)) ([2a20844](https://github.com/chasef07/abita_s2s/commit/2a2084491c875a34122f698247baa8cb599557b0))

## [0.32.0](https://github.com/chasef07/abita_s2s/compare/v0.31.1...v0.32.0) (2026-11-21)


### Features

* **voice:** delegate reasoning to gpt-6.1-terra at high effort ([#307](https://github.com/chasef07/abita_s2s/issues/307)) ([ded3f40](https://github.com/chasef07/abita_s2s/commit/ded3f40e3390f212d764f6301a826311de0b9ad8))

## [0.31.1](https://github.com/chasef07/abita_s2s/compare/v0.31.0...v0.31.1) (2026-11-20)


### Bug Fixes

* **prompts:** transfer callers who ask for a person, and cut duplicated rules ([#303](https://github.com/chasef07/abita_s2s/issues/303)) ([20471e2](https://github.com/chasef07/abita_s2s/commit/20471e265c8f544f0f456ef5e9d52ef64f52e8f1))

## [0.31.0](https://github.com/chasef07/abita_s2s/compare/v0.30.1...v0.31.0) (2026-11-19)


### Features

* **voice:** run gpt-live-1.1 with the bossa voice ([#304](https://github.com/chasef07/abita_s2s/issues/304)) ([2c0fe7d](https://github.com/chasef07/abita_s2s/commit/2c0fe7d1a33a088653dcef88959e1bfc483507b2))

## [0.30.1](https://github.com/chasef07/abita_s2s/compare/v0.30.0...v0.30.1) (2026-11-18)


### Bug Fixes

* **prompts:** stop transferring gradual symptoms and offering transfers for routine work ([#299](https://github.com/chasef07/abita_s2s/issues/299)) ([b0ba7dd](https://github.com/chasef07/abita_s2s/commit/b0ba7ddb7989d41d59fd156b76e6cafd4eb4efac))

## [0.30.0](https://github.com/chasef07/abita_s2s/compare/v0.29.4...v0.30.0) (2026-11-17)


### Features

* **model:** replace DelegationWatchdog with LiveKit delegation recovery ([#296](https://github.com/chasef07/abita_s2s/issues/296)) ([b2b63ef](https://github.com/chasef07/abita_s2s/commit/b2b63efd523d7d7d9ff5357d694a16d148e4ce87))


### Bug Fixes

* **call-control:** end the call after the goodbye turn instead of waiting for a reply ([#297](https://github.com/chasef07/abita_s2s/issues/297)) ([677c281](https://github.com/chasef07/abita_s2s/commit/677c281b7a4dfafbbd00b42ec4796e20f6a284d1))
* **runtime:** prepare TLS and the HTTP stack once per worker process ([#295](https://github.com/chasef07/abita_s2s/issues/295)) ([9b5f22a](https://github.com/chasef07/abita_s2s/commit/9b5f22affb654f1da5727b903f3241d285964cb2))

## [0.29.4](https://github.com/chasef07/abita_s2s/compare/v0.29.3...v0.29.4) (2026-11-13)


### Bug Fixes

* **prompts:** stop staff tasks for late arrivals, detail requests, and returned calls ([#292](https://github.com/chasef07/abita_s2s/issues/292)) ([ebe4de6](https://github.com/chasef07/abita_s2s/commit/ebe4de679ae153282c54d2e4d3c728d65ddbd696))

## [0.29.3](https://github.com/chasef07/abita_s2s/compare/v0.29.2...v0.29.3) (2026-11-10)


### Bug Fixes

* **labels:** resolve calls whose scheduling request completed ([#290](https://github.com/chasef07/abita_s2s/issues/290)) ([f8462f1](https://github.com/chasef07/abita_s2s/commit/f8462f1e58f36ec0f18da03688cee7f414f3a9eb))

## [0.29.2](https://github.com/chasef07/abita_s2s/compare/v0.29.1...v0.29.2) (2026-11-10)


### Bug Fixes

* **prompts:** match insurance plans by company and type, book before referral details ([#288](https://github.com/chasef07/abita_s2s/issues/288)) ([c05c3d2](https://github.com/chasef07/abita_s2s/commit/c05c3d25df94b9cd9c2678d480b502eddbf32d99))

## [0.29.1](https://github.com/chasef07/abita_s2s/compare/v0.29.0...v0.29.1) (2026-11-08)


### Miscellaneous Chores

* release 0.29.1 ([#286](https://github.com/chasef07/abita_s2s/issues/286)) ([e5823e7](https://github.com/chasef07/abita_s2s/commit/e5823e7f7f89965eb433a4fc13bf6973c95d32df))

## [0.29.0](https://github.com/chasef07/abita_s2s/compare/v0.28.3...v0.29.0) (2026-11-07)


### Features

* **scheduling:** search moves from the appointment ([#280](https://github.com/chasef07/abita_s2s/issues/280)) ([190de53](https://github.com/chasef07/abita_s2s/commit/190de53467ee5f41befca608ae91eb8f22c93ded))

## [0.28.3](https://github.com/chasef07/abita_s2s/compare/v0.28.2...v0.28.3) (2026-11-07)


### Bug Fixes

* **identity:** stop serving stale charts and leaked appointments ([#279](https://github.com/chasef07/abita_s2s/issues/279)) ([16bdea1](https://github.com/chasef07/abita_s2s/commit/16bdea1d3586cccc037c5bcd304f2ea58f4d5581))

## [0.28.2](https://github.com/chasef07/abita_s2s/compare/v0.28.1...v0.28.2) (2026-11-05)


### Bug Fixes

* **scheduling:** reschedule booked visits without re-checking the plan ([#271](https://github.com/chasef07/abita_s2s/issues/271)) ([05cf19e](https://github.com/chasef07/abita_s2s/commit/05cf19e5757b9c6da8aeafd914d9c954d12cbf6f))

## [0.28.1](https://github.com/chasef07/abita_s2s/compare/v0.28.0...v0.28.1) (2026-11-05)


### Bug Fixes

* **prompts:** act on the caller's stated need with 35% smaller prompts ([#266](https://github.com/chasef07/abita_s2s/issues/266)) ([1a0d51d](https://github.com/chasef07/abita_s2s/commit/1a0d51d57e6ec476359680ee2b3cada3b500c10a))
* **tools:** give each tool its own rules and describe every argument ([#267](https://github.com/chasef07/abita_s2s/issues/267)) ([586ecec](https://github.com/chasef07/abita_s2s/commit/586ecec37e905041eff095bb3a7033a6cb983cf3))

## [0.28.0](https://github.com/chasef07/abita_s2s/compare/v0.27.2...v0.28.0) (2026-11-04)


### Features

* **labels:** have the full jury vote on call intent and outcome ([#263](https://github.com/chasef07/abita_s2s/issues/263)) ([7fa9630](https://github.com/chasef07/abita_s2s/commit/7fa963000d730f5e364792ce84acbc36f2c66f09))

## [0.27.2](https://github.com/chasef07/abita_s2s/compare/v0.27.1...v0.27.2) (2026-11-02)


### Bug Fixes

* **scheduling:** keep appointment refs across insurance updates and drop dead call state ([#260](https://github.com/chasef07/abita_s2s/issues/260)) ([24f10fa](https://github.com/chasef07/abita_s2s/commit/24f10fa816610f6a18c28a02136f5095f6454ab5))


### Performance Improvements

* **startup:** reuse middleware connections and start the phone lookup early ([#262](https://github.com/chasef07/abita_s2s/issues/262)) ([8d831cf](https://github.com/chasef07/abita_s2s/commit/8d831cf2f072f7b93774bfa906959e9f0f1caead))

## [0.27.1](https://github.com/chasef07/abita_s2s/compare/v0.27.0...v0.27.1) (2026-11-02)


### Bug Fixes

* act on the 2026-11-02 call review with smaller prompts ([#258](https://github.com/chasef07/abita_s2s/issues/258)) ([29834f3](https://github.com/chasef07/abita_s2s/commit/29834f36720fea5c975b4545d21ebaaf05c1261d))
* **insurance:** tell callers their plan needs a PCP referral or prior authorization ([#259](https://github.com/chasef07/abita_s2s/issues/259)) ([7d26e00](https://github.com/chasef07/abita_s2s/commit/7d26e0057e2a663decbcf5a563b0758c928479af))
* **scheduling:** name the patient in availability and booking results ([#253](https://github.com/chasef07/abita_s2s/issues/253)) ([e0d7b25](https://github.com/chasef07/abita_s2s/commit/e0d7b257183520c8bf8394f39fcefe2bd4299e03))

## [0.27.0](https://github.com/chasef07/abita_s2s/compare/v0.26.1...v0.27.0) (2026-10-31)


### Features

* **judges:** flag a caller's insurance that is not on the office's insurance list ([#251](https://github.com/chasef07/abita_s2s/issues/251)) ([abbdda7](https://github.com/chasef07/abita_s2s/commit/abbdda7beb9dcb521f2ef164859f95c9cc7fe109))

## [0.26.1](https://github.com/chasef07/abita_s2s/compare/v0.26.0...v0.26.1) (2026-10-31)


### Bug Fixes

* **judges:** stop false flags from the emergency, transfer, office and call-ending judges ([#247](https://github.com/chasef07/abita_s2s/issues/247)) ([b242608](https://github.com/chasef07/abita_s2s/commit/b242608d85891927eaee3f026994df49c716ce57))
* **scheduling:** stop sending patientStatus to the middleware ([#248](https://github.com/chasef07/abita_s2s/issues/248)) ([35b3afd](https://github.com/chasef07/abita_s2s/commit/35b3afd8384ce56d4e7b43612a0f3070d1f9d430))

## [0.26.0](https://github.com/chasef07/abita_s2s/compare/v0.25.2...v0.26.0) (2026-10-31)


### Features

* **insurance:** log the catalog revision each plan list came from ([#245](https://github.com/chasef07/abita_s2s/issues/245)) ([3d7af40](https://github.com/chasef07/abita_s2s/commit/3d7af4030cb77dc3f975fb5ec0cf1e86ad582ad0))

## [0.25.2](https://github.com/chasef07/abita_s2s/compare/v0.25.1...v0.25.2) (2026-10-30)


### Bug Fixes

* **judges:** count only practice-specific questions as knowledge gaps ([#244](https://github.com/chasef07/abita_s2s/issues/244)) ([e73cb23](https://github.com/chasef07/abita_s2s/commit/e73cb23c83a4d33b149f7c57aa5e194e44a90a7e))

## [0.25.1](https://github.com/chasef07/abita_s2s/compare/v0.25.0...v0.25.1) (2026-10-30)


### Bug Fixes

* **insurance:** list the carrier's plans per visit type and confirm the one the staff note names ([#242](https://github.com/chasef07/abita_s2s/issues/242)) ([4f415df](https://github.com/chasef07/abita_s2s/commit/4f415df2e0b81e831c97213c15bfc6a6fd054fa1))

## [0.25.0](https://github.com/chasef07/abita_s2s/compare/v0.24.0...v0.25.0) (2026-10-29)


### Features

* **insurance:** insurance list in the prompt and plan IDs instead of check_insurance ([#240](https://github.com/chasef07/abita_s2s/issues/240)) ([6bf6515](https://github.com/chasef07/abita_s2s/commit/6bf65159317c6ad88c2eb37d0c10caffbd636cac))

## [0.24.0](https://github.com/chasef07/abita_s2s/compare/v0.23.2...v0.24.0) (2026-10-29)


### Features

* **judges:** name the caller line behind a knowledge gap ([#236](https://github.com/chasef07/abita_s2s/issues/236)) ([0dbf1af](https://github.com/chasef07/abita_s2s/commit/0dbf1af43e38ca6eb0db9e0649d9e458cdc8b118))

## [0.23.2](https://github.com/chasef07/abita_s2s/compare/v0.23.1...v0.23.2) (2026-10-29)


### Bug Fixes

* **evaluation:** judge calls against named policy fields, not the whole agent prompt ([#235](https://github.com/chasef07/abita_s2s/issues/235)) ([42ceabc](https://github.com/chasef07/abita_s2s/commit/42ceabc2618e941e8fb426aef244b2c33b5e737e))

## [0.23.1](https://github.com/chasef07/abita_s2s/compare/v0.23.0...v0.23.1) (2026-10-28)


### Bug Fixes

* **evaluation:** use the paid Baseten mammoth-1 juror ([#233](https://github.com/chasef07/abita_s2s/issues/233)) ([16360a2](https://github.com/chasef07/abita_s2s/commit/16360a218999cf2a8e64fc100b8a5091db496d30))

## [0.23.0](https://github.com/chasef07/abita_s2s/compare/v0.22.0...v0.23.0) (2026-10-27)


### Features

* **insurance:** send an explicit selfPay flag from check_insurance ([#229](https://github.com/chasef07/abita_s2s/issues/229)) ([18cc507](https://github.com/chasef07/abita_s2s/commit/18cc5077e735ce0bd718c7947f4c2b39fc86ae91))


### Bug Fixes

* **evaluation:** cut transfer and call-ended judge false positives ([#231](https://github.com/chasef07/abita_s2s/issues/231)) ([842337c](https://github.com/chasef07/abita_s2s/commit/842337c6b3da52c70026935dec966323dd821982))
* **evaluation:** retry transient OpenRouter errors for call labels like jurors ([#232](https://github.com/chasef07/abita_s2s/issues/232)) ([55389e1](https://github.com/chasef07/abita_s2s/commit/55389e1db17e6ce9971aad8fee0d5bc2d29b33a3))
* **prompts:** ask for the referring doctor's phone and address during intake ([#227](https://github.com/chasef07/abita_s2s/issues/227)) ([979c0d0](https://github.com/chasef07/abita_s2s/commit/979c0d004889613e37b1821501988826ce06bfe4))
* **scheduling:** report cancellation uncertain when a reschedule response is lost ([#226](https://github.com/chasef07/abita_s2s/issues/226)) ([01a939a](https://github.com/chasef07/abita_s2s/commit/01a939a14edef7ae325191c5610f0fd9dd9e5ee1))

## [0.22.0](https://github.com/chasef07/abita_s2s/compare/v0.21.0...v0.22.0) (2026-10-26)


### Features

* **prompts:** structure prompts with markdown headings and render office knowledge entries as headings ([#224](https://github.com/chasef07/abita_s2s/issues/224)) ([e0b595e](https://github.com/chasef07/abita_s2s/commit/e0b595e6039da083b786de0926ca11442c2f6bac))

## [0.21.0](https://github.com/chasef07/abita_s2s/compare/v0.20.4...v0.21.0) (2026-10-25)


### Features

* **knowledge:** load the called office's knowledge into Abita's prompt at call start and remove knowledge search ([#222](https://github.com/chasef07/abita_s2s/issues/222)) ([5b43896](https://github.com/chasef07/abita_s2s/commit/5b43896fe85d48fa4f9bbdda101e2f8ea33a9a0c))

## [0.20.4](https://github.com/chasef07/abita_s2s/compare/v0.20.3...v0.20.4) (2026-10-25)


### Bug Fixes

* **prompts:** ask which condition a generic medical follow-up is for ([#219](https://github.com/chasef07/abita_s2s/issues/219)) ([260fa83](https://github.com/chasef07/abita_s2s/commit/260fa8319557c64880d63b70780a6e1333ea9757))

## [0.20.3](https://github.com/chasef07/abita_s2s/compare/v0.20.2...v0.20.3) (2026-10-23)


### Bug Fixes

* **config:** register local workers under a developer agent name ([#207](https://github.com/chasef07/abita_s2s/issues/207)) ([6fab028](https://github.com/chasef07/abita_s2s/commit/6fab028502f0e1c746e579e7c3e00c6c7eb44585))

## [0.20.2](https://github.com/chasef07/abita_s2s/compare/v0.20.1...v0.20.2) (2026-10-22)


### Miscellaneous Chores

* release 0.20.2 ([a99fbc9](https://github.com/chasef07/abita_s2s/commit/a99fbc99b5580f87017bbf897e379d57b715c5ce))

## [0.20.1](https://github.com/chasef07/abita_s2s/compare/v0.20.0...v0.20.1) (2026-10-22)


### Bug Fixes

* **voice:** SpawnThinking delegation, spoken stalls and check-ins, end_call hold, sequential tools, seeded greeting ([#198](https://github.com/chasef07/abita_s2s/issues/198)) ([b640376](https://github.com/chasef07/abita_s2s/commit/b6403762570c4e284d827232b3112299289b6567))

## [0.20.0](https://github.com/chasef07/abita_s2s/compare/v0.19.4...v0.20.0) (2026-10-21)


### Features

* **scheduling:** collect referring doctor phone and address for referred new patients ([#196](https://github.com/chasef07/abita_s2s/issues/196)) ([7c1465f](https://github.com/chasef07/abita_s2s/commit/7c1465f768bb0d349b5589a4c8d5d5d5413dbe35))

## [0.19.4](https://github.com/chasef07/abita_s2s/compare/v0.19.3...v0.19.4) (2026-10-19)


### Bug Fixes

* **evaluation:** accept two-decimal rounded label probabilities ([#194](https://github.com/chasef07/abita_s2s/issues/194)) ([04a3e7c](https://github.com/chasef07/abita_s2s/commit/04a3e7c106bf5cf00112da8671d7e6df9c7e81b5))

## [0.19.3](https://github.com/chasef07/abita_s2s/compare/v0.19.2...v0.19.3) (2026-10-18)


### Bug Fixes

* **evaluation:** derive transferred outcome from tool calls ([#192](https://github.com/chasef07/abita_s2s/issues/192)) ([9cc456b](https://github.com/chasef07/abita_s2s/commit/9cc456b0f724cdfda1da7c3ab146cd5967d1a1f9))

## [0.19.2](https://github.com/chasef07/abita_s2s/compare/v0.19.1...v0.19.2) (2026-10-18)


### Bug Fixes

* **evaluation:** restore caller sentiment scoring ([#190](https://github.com/chasef07/abita_s2s/issues/190)) ([6724416](https://github.com/chasef07/abita_s2s/commit/672441631273d66489d0f86ba49b2e60906059fd))

## [0.19.1](https://github.com/chasef07/abita_s2s/compare/v0.19.0...v0.19.1) (2026-10-17)


### Bug Fixes

* mark knowledge check N/A when the tool did not run ([#188](https://github.com/chasef07/abita_s2s/issues/188)) ([05cb05a](https://github.com/chasef07/abita_s2s/commit/05cb05ab9ad4f66b855c64d372d278d48dc44351))

## [0.19.0](https://github.com/chasef07/abita_s2s/compare/v0.18.0...v0.19.0) (2026-10-17)


### Features

* move call intent and outcome judging into S2S ([#185](https://github.com/chasef07/abita_s2s/issues/185)) ([7fc5cad](https://github.com/chasef07/abita_s2s/commit/7fc5cadb0d1515830d664864f0a8d735adbf86f5))

## [0.18.0](https://github.com/chasef07/abita_s2s/compare/v0.17.2...v0.18.0) (2026-10-17)


### Features

* **evaluation:** replace scorecard with six failure judges (ACU-150) ([#183](https://github.com/chasef07/abita_s2s/issues/183)) ([8aede2c](https://github.com/chasef07/abita_s2s/commit/8aede2cd983adc6832b9c1408b85efcf7329c65c))

## [0.17.2](https://github.com/chasef07/abita_s2s/compare/v0.17.1...v0.17.2) (2026-10-16)


### Maintenance

* **evaluation:** replace Microsoft juror with Liquid d1-ultra ([#181](https://github.com/chasef07/abita_s2s/issues/181)) ([847188c](https://github.com/chasef07/abita_s2s/commit/847188c7b538306903b43e9036d8f5a56027e718))
* **evaluation:** upgrade Jev juror to 1.14 ([#180](https://github.com/chasef07/abita_s2s/issues/180)) ([d1d2fe7](https://github.com/chasef07/abita_s2s/commit/d1d2fe794954d5c4df2ed45dfb335156ee4e4153))

## [0.17.1](https://github.com/chasef07/abita_s2s/compare/v0.17.0...v0.17.1) (2026-10-16)


### Bug Fixes

* **scheduling:** refresh appointments after rejected reschedules ([#176](https://github.com/chasef07/abita_s2s/issues/176)) ([43f0919](https://github.com/chasef07/abita_s2s/commit/43f09197910af1b42ce44593ed813e401d047b78))

## [0.17.0](https://github.com/chasef07/abita_s2s/compare/v0.16.3...v0.17.0) (2026-10-15)


### Features

* **scheduling:** announce North Miami Beach to Hollywood routine-vision callers ([#174](https://github.com/chasef07/abita_s2s/issues/174)) ([35aecb8](https://github.com/chasef07/abita_s2s/commit/35aecb8cf968d59003ea67fbe1efabac0cb0a1c8))

## [0.16.3](https://github.com/chasef07/abita_s2s/compare/v0.16.2...v0.16.3) (2026-10-14)


### Bug Fixes

* **patients:** ask 'registered with us' and route no-match lookups to new patient intake ([#171](https://github.com/chasef07/abita_s2s/issues/171)) ([de28c61](https://github.com/chasef07/abita_s2s/commit/de28c61ad4d334577d07eb8de5f9524434771587))
* **prompts:** default ordinary trouble seeing to routine vision unless medical ([#173](https://github.com/chasef07/abita_s2s/issues/173)) ([adc0d89](https://github.com/chasef07/abita_s2s/commit/adc0d89cc5cefb1b7915190d35699c16456384c9))

## [0.16.2](https://github.com/chasef07/abita_s2s/compare/v0.16.1...v0.16.2) (2026-10-14)


### Bug Fixes

* **deps:** bump livekit-agents 1.8.7 and uv 0.13.1, keep trace redaction on OTel 1.45 ([#168](https://github.com/chasef07/abita_s2s/issues/168)) ([892350c](https://github.com/chasef07/abita_s2s/commit/892350c3f6e031cca0f1e7396f450432e78ef8c4))
* **scheduling:** treat definite booking rejections as rejected, not uncertain ([#170](https://github.com/chasef07/abita_s2s/issues/170)) ([29e18d1](https://github.com/chasef07/abita_s2s/commit/29e18d16aecb8630c266e0296e98baf3f649884c))

## [0.16.1](https://github.com/chasef07/abita_s2s/compare/v0.16.0...v0.16.1) (2026-10-13)


### Bug Fixes

* **observability:** trace GPT-Live like upstream livekit/agents[#7408](https://github.com/chasef07/abita_s2s/issues/7408) ([#166](https://github.com/chasef07/abita_s2s/issues/166)) ([aff30c9](https://github.com/chasef07/abita_s2s/commit/aff30c90941b2e0d980eb26599173d4de202d5f1))

## [0.16.0](https://github.com/chasef07/abita_s2s/compare/v0.15.0...v0.16.0) (2026-10-13)


### Features

* **observability:** judge set v7 and degenerate juror answers as errors ([#165](https://github.com/chasef07/abita_s2s/issues/165)) ([8d55a1c](https://github.com/chasef07/abita_s2s/commit/8d55a1c380b64a5412272d45391c65d612140c18))


### Bug Fixes

* **scheduling:** stop a stale-slot second move from replaying the first move ([#163](https://github.com/chasef07/abita_s2s/issues/163)) ([2b409fb](https://github.com/chasef07/abita_s2s/commit/2b409fb64a5e14a92c5445ff7c2ef3385b1148cf))

## [0.15.0](https://github.com/chasef07/abita_s2s/compare/v0.14.1...v0.15.0) (2026-10-11)


### Features

* **observability:** scorecard v6 asks a three-model jury on OpenRouter (ACU-99) ([#148](https://github.com/chasef07/abita_s2s/issues/148)) ([a88f33c](https://github.com/chasef07/abita_s2s/commit/a88f33cda9c4f9aad8eddf247d8e71608e263ed5))


### Performance Improvements

* **observability:** ask each juror every question in one request ([#160](https://github.com/chasef07/abita_s2s/issues/160)) ([851d272](https://github.com/chasef07/abita_s2s/commit/851d2724099f1b7f75c20e54f716800c7aebaeac))

## [0.14.1](https://github.com/chasef07/abita_s2s/compare/v0.14.0...v0.14.1) (2026-10-10)


### Bug Fixes

* **deps:** bump LiveKit agents to 1.8.6 and skip unused local model preload ([#158](https://github.com/chasef07/abita_s2s/issues/158)) ([0d677b2](https://github.com/chasef07/abita_s2s/commit/0d677b2fa4b85d1d21c24ff030d80f0137bd942b))

## [0.14.0](https://github.com/chasef07/abita_s2s/compare/v0.13.4...v0.14.0) (2026-10-08)


### Features

* **scheduling:** offer open slots first in a day calendar with readable refs ([#155](https://github.com/chasef07/abita_s2s/issues/155)) ([71c196a](https://github.com/chasef07/abita_s2s/commit/71c196a899b000b59200821022759cfa273be34f))

## [0.13.4](https://github.com/chasef07/abita_s2s/compare/v0.13.3...v0.13.4) (2026-10-08)


### Bug Fixes

* **prompts:** stop narrating unstarted actions and ask symptom and new-patient status first ([#153](https://github.com/chasef07/abita_s2s/issues/153)) ([90380d1](https://github.com/chasef07/abita_s2s/commit/90380d122b5b63d85e7561da4f57b0dbb1e89924))

## [0.13.3](https://github.com/chasef07/abita_s2s/compare/v0.13.2...v0.13.3) (2026-10-08)


### Bug Fixes

* **insurance:** write check_insurance answers here from decision fields ([#151](https://github.com/chasef07/abita_s2s/issues/151)) ([4611ba0](https://github.com/chasef07/abita_s2s/commit/4611ba09a52532e4efc86980641cfa29feb8d675))

## [0.13.2](https://github.com/chasef07/abita_s2s/compare/v0.13.1...v0.13.2) (2026-10-07)


### Bug Fixes

* **prompts:** drop the active-benefits disclaimer from insurance answers ([#149](https://github.com/chasef07/abita_s2s/issues/149)) ([1f005b3](https://github.com/chasef07/abita_s2s/commit/1f005b3121edb226cc511f28f36c85cf5cc3f270))

## [0.13.1](https://github.com/chasef07/abita_s2s/compare/v0.13.0...v0.13.1) (2026-10-06)


### Bug Fixes

* stop spoken announcements from blocking appointment writes and transfers ([#145](https://github.com/chasef07/abita_s2s/issues/145)) ([7e097f3](https://github.com/chasef07/abita_s2s/commit/7e097f36d85cead44467f7823dd53d878e03e298))

## [0.13.0](https://github.com/chasef07/abita_s2s/compare/v0.12.1...v0.13.0) (2026-10-06)


### Features

* **voice:** hand undelegated caller turns to the backend ([#142](https://github.com/chasef07/abita_s2s/issues/142)) ([57e7ee7](https://github.com/chasef07/abita_s2s/commit/57e7ee7c095839d5459efe89f1462b592c5feee9))
* **voice:** run the thinker at high reasoning effort ([#143](https://github.com/chasef07/abita_s2s/issues/143)) ([5b909cf](https://github.com/chasef07/abita_s2s/commit/5b909cfe2ba57b4df61954010cd495be276b52f0))


### Bug Fixes

* **prompts:** delegate first, never claim unconfirmed outcomes, ground office facts ([#141](https://github.com/chasef07/abita_s2s/issues/141)) ([52dfa78](https://github.com/chasef07/abita_s2s/commit/52dfa78844d2f9d044dc1cd11d59c5b6ec21cc98))

## [0.12.1](https://github.com/chasef07/abita_s2s/compare/v0.12.0...v0.12.1) (2026-10-06)


### Bug Fixes

* **deps:** bump LiveKit agents, uv, Python, and CI actions ([#140](https://github.com/chasef07/abita_s2s/issues/140)) ([d534d45](https://github.com/chasef07/abita_s2s/commit/d534d455a3017818b066103ce3ad4870d42ec0e3))
* **voice:** report partial registrations and keep slots on a mistyped ref ([#136](https://github.com/chasef07/abita_s2s/issues/136)) ([26c0357](https://github.com/chasef07/abita_s2s/commit/26c035775943d98d1c6e29ce86c42867395e89e7))

## [0.12.0](https://github.com/chasef07/abita_s2s/compare/v0.11.4...v0.12.0) (2026-10-05)


### Features

* **insurance:** send insurance plan IDs on registration writes ([#129](https://github.com/chasef07/abita_s2s/issues/129)) ([c96b6f2](https://github.com/chasef07/abita_s2s/commit/c96b6f27377fa3a8ea78055c92813d2124aed3a7))


### Bug Fixes

* correctness fixes from codebase review ([#132](https://github.com/chasef07/abita_s2s/issues/132)) ([7ed2971](https://github.com/chasef07/abita_s2s/commit/7ed2971939b6e6af7b07b2889e50261e8d557c83))
* **reporting:** deliver the closeout within the process shutdown budget ([#133](https://github.com/chasef07/abita_s2s/issues/133)) ([64b862c](https://github.com/chasef07/abita_s2s/commit/64b862ce0402df0d5536b9f5e361ecca8da3d2b8))

## [0.11.4](https://github.com/chasef07/abita_s2s/compare/v0.11.3...v0.11.4) (2026-10-02)


### Bug Fixes

* **knowledge:** search one office topic per short English query ([#130](https://github.com/chasef07/abita_s2s/issues/130)) ([f402811](https://github.com/chasef07/abita_s2s/commit/f402811472e9a0be7481f16a27f06c90b542232e))
* **voice:** triage medical and routine vision visits in one place ([#128](https://github.com/chasef07/abita_s2s/issues/128)) ([aff5d9a](https://github.com/chasef07/abita_s2s/commit/aff5d9a009b867f08023883e86c304faed572800))

## [0.11.3](https://github.com/chasef07/abita_s2s/compare/v0.11.2...v0.11.3) (2026-10-02)


### Bug Fixes

* **voice:** delegate silently and announce actions in the call's language ([#126](https://github.com/chasef07/abita_s2s/issues/126)) ([abb29ce](https://github.com/chasef07/abita_s2s/commit/abb29ced3fcb7bb4cbf62229655247e8db44c442))

## [0.11.2](https://github.com/chasef07/abita_s2s/compare/v0.11.1...v0.11.2) (2026-10-02)


### Bug Fixes

* **evaluation:** remove request-understood judge ([34c99ea](https://github.com/chasef07/abita_s2s/commit/34c99ea7b7152e229996a21c66d3b5deb157f97a))
* **evaluation:** remove request-understood judge ([7057457](https://github.com/chasef07/abita_s2s/commit/7057457fec6cad0ee5bc9e3181aa70dbf76ec66a))

## [0.11.1](https://github.com/chasef07/abita_s2s/compare/v0.11.0...v0.11.1) (2026-10-01)


### Bug Fixes

* **prompts:** delegate caller answers instead of stalling ([#120](https://github.com/chasef07/abita_s2s/issues/120)) ([df0e9fa](https://github.com/chasef07/abita_s2s/commit/df0e9fae83c0b39e252acda2792eac111bfde320))

## [0.11.0](https://github.com/chasef07/abita_s2s/compare/v0.10.2...v0.11.0) (2026-10-01)


### Features

* check in on silent callers ([#114](https://github.com/chasef07/abita_s2s/issues/114)) ([80e202a](https://github.com/chasef07/abita_s2s/commit/80e202ae50d53ea0aa9cf09c966a191a27ea0099))


### Bug Fixes

* **simulation:** working sandbox evals and simpler expectations ([#117](https://github.com/chasef07/abita_s2s/issues/117)) ([7c6b1e9](https://github.com/chasef07/abita_s2s/commit/7c6b1e91d1cdd5f117a31cad1fa0a85e174564d9))

## [0.10.2](https://github.com/chasef07/abita_s2s/compare/v0.10.1...v0.10.2) (2026-09-30)


### Miscellaneous Chores

* **release:** trigger 0.10.2 ([73185db](https://github.com/chasef07/abita_s2s/commit/73185dbb5a75a681405b0c080c4ab04cc8ee42cd))

## [0.10.1](https://github.com/chasef07/abita_s2s/compare/v0.10.0...v0.10.1) (2026-09-29)


### Bug Fixes

* **identity:** keep the active patient over stale phone matches ([#108](https://github.com/chasef07/abita_s2s/issues/108)) ([9614fae](https://github.com/chasef07/abita_s2s/commit/9614faeb68687177f74d7784128b13acc0e32526))

## [0.10.0](https://github.com/chasef07/abita_s2s/compare/v0.9.9...v0.10.0) (2026-09-29)


### Features

* disclose AI identity, scope referral questions, and skip short-call evaluation ([#106](https://github.com/chasef07/abita_s2s/issues/106)) ([d59c102](https://github.com/chasef07/abita_s2s/commit/d59c102e8dd1abc8c8d33d44af2a1eb535061c91))

## [0.9.9](https://github.com/chasef07/abita_s2s/compare/v0.9.8...v0.9.9) (2026-09-28)


### Miscellaneous Chores

* release 0.9.9 ([1e6c0d4](https://github.com/chasef07/abita_s2s/commit/1e6c0d49f2a68af067eaf714a8e34971420d8095))

## [0.9.8](https://github.com/chasef07/abita_s2s/compare/v0.9.7...v0.9.8) (2026-09-28)


### Bug Fixes

* **evaluation:** scope appointment checks and split judge definitions ([#102](https://github.com/chasef07/abita_s2s/issues/102)) ([e413eb9](https://github.com/chasef07/abita_s2s/commit/e413eb98df42772df5a67d4de86bc005917db3a1))

## [0.9.7](https://github.com/chasef07/abita_s2s/compare/v0.9.6...v0.9.7) (2026-09-27)


### Bug Fixes

* **prompts:** ground office answers and flag unsupported claims ([#100](https://github.com/chasef07/abita_s2s/issues/100)) ([8a13ad7](https://github.com/chasef07/abita_s2s/commit/8a13ad713850b5a29211ed0340cde1100479be31))

## [0.9.6](https://github.com/chasef07/abita_s2s/compare/v0.9.5...v0.9.6) (2026-09-27)


### Bug Fixes

* **prompts:** ground office answers in backend results ([#98](https://github.com/chasef07/abita_s2s/issues/98)) ([ce750d6](https://github.com/chasef07/abita_s2s/commit/ce750d68715efcb9cf9c91d8be77fa8b0a22aa85))

## [0.9.5](https://github.com/chasef07/abita_s2s/compare/v0.9.4...v0.9.5) (2026-09-27)


### Bug Fixes

* clarify staff task category routing ([#86](https://github.com/chasef07/abita_s2s/issues/86)) ([a92ef08](https://github.com/chasef07/abita_s2s/commit/a92ef087a995a516bb68b1b57a6bfa62f26790e4))
* submit editable staff task drafts at call closeout ([#85](https://github.com/chasef07/abita_s2s/issues/85)) ([642ab92](https://github.com/chasef07/abita_s2s/commit/642ab92023256f03e7a72de82e79cb5d993fae1c))

## [0.9.4](https://github.com/chasef07/abita_s2s/compare/v0.9.3...v0.9.4) (2026-09-27)


### Performance Improvements

* drop uv from runtime image and skip redundant per-call work ([#87](https://github.com/chasef07/abita_s2s/issues/87)) ([84fc40d](https://github.com/chasef07/abita_s2s/commit/84fc40d8934d4a42e4cbe00c2623ecdbc9fd91e0))

## [0.9.3](https://github.com/chasef07/abita_s2s/compare/v0.9.2...v0.9.3) (2026-09-25)


### Bug Fixes

* preserve Product call numbers and Sweetwater Optical routing ([#82](https://github.com/chasef07/abita_s2s/issues/82)) ([2ac5b84](https://github.com/chasef07/abita_s2s/commit/2ac5b845f7c80f15d4e768909f33cd1075063fef))

## [0.9.2](https://github.com/chasef07/abita_s2s/compare/v0.9.1...v0.9.2) (2026-09-24)


### Bug Fixes

* announce booking and rescheduling before appointment writes ([#80](https://github.com/chasef07/abita_s2s/issues/80)) ([dd64e04](https://github.com/chasef07/abita_s2s/commit/dd64e0419da7fe582c693774706c0a5c271126e2))

## [0.9.1](https://github.com/chasef07/abita_s2s/compare/v0.9.0...v0.9.1) (2026-09-24)


### Bug Fixes

* prompt continued intake and evaluate conversational stalls ([#78](https://github.com/chasef07/abita_s2s/issues/78)) ([42075ea](https://github.com/chasef07/abita_s2s/commit/42075ea0aaf58d45660925190556f2caf489974f))

## [0.9.0](https://github.com/chasef07/abita_s2s/compare/v0.8.0...v0.9.0) (2026-09-24)


### Features

* add Jev scorecard and preserve partial evaluations ([#74](https://github.com/chasef07/abita_s2s/issues/74)) ([7b84dd1](https://github.com/chasef07/abita_s2s/commit/7b84dd15b17f399a461bff349e67f78b6e2abf67))
* **observability:** trace GPT-Live and export to Google Cloud ([#76](https://github.com/chasef07/abita_s2s/issues/76)) ([635ff55](https://github.com/chasef07/abita_s2s/commit/635ff559f604d43b947740fe27f642cff8a1adcf))

## [0.8.0](https://github.com/chasef07/abita_s2s/compare/v0.7.1...v0.8.0) (2026-09-24)


### Features

* **eligibility:** retain physician checks and link appointment evidence ([#72](https://github.com/chasef07/abita_s2s/issues/72)) ([2e84c0f](https://github.com/chasef07/abita_s2s/commit/2e84c0fd5f4eb159d1778ad1067e8428e49f36be))

## [0.7.1](https://github.com/chasef07/abita_s2s/compare/v0.7.0...v0.7.1) (2026-09-23)


### Bug Fixes

* support registering multiple new patients per call ([#70](https://github.com/chasef07/abita_s2s/issues/70)) ([75a19e8](https://github.com/chasef07/abita_s2s/commit/75a19e86e6d6a24b5d626ba6c02b478d7a915af2))

## [0.7.0](https://github.com/chasef07/abita_s2s/compare/v0.6.5...v0.7.0) (2026-09-23)


### Features

* add Jev evaluations and version agent component folders ([#57](https://github.com/chasef07/abita_s2s/issues/57)) ([9589652](https://github.com/chasef07/abita_s2s/commit/95896528171473f276fd47eb95e9c5b1b64ed937))

## [0.6.5](https://github.com/chasef07/abita_s2s/compare/v0.6.4...v0.6.5) (2026-09-22)


### Bug Fixes

* log OpenAI live session IDs for call correlation ([#62](https://github.com/chasef07/abita_s2s/issues/62)) ([3acdeee](https://github.com/chasef07/abita_s2s/commit/3acdeee3dffa742712aec759e1aec66e47fb889e))
* remove GPT-4o-mini post-call judges ([#63](https://github.com/chasef07/abita_s2s/issues/63)) ([8dcf439](https://github.com/chasef07/abita_s2s/commit/8dcf43908eeeb3273edda79af6995f7bd0ef26e4))
* **scheduling:** distinguish confirmed appointment slots ([#66](https://github.com/chasef07/abita_s2s/issues/66)) ([3f0f41a](https://github.com/chasef07/abita_s2s/commit/3f0f41a9e86c0293759f52b4e6ae4e729bd4f6d3))

## [0.6.4](https://github.com/chasef07/abita_s2s/compare/v0.6.3...v0.6.4) (2026-09-22)


### Bug Fixes

* clarify speaker call completion prompt ([#58](https://github.com/chasef07/abita_s2s/issues/58)) ([9bc03fe](https://github.com/chasef07/abita_s2s/commit/9bc03fed1ae0ec0653f0afc70023d057b5a71f1c))
* prewarm AnyIO socket imports before calls ([#60](https://github.com/chasef07/abita_s2s/issues/60)) ([514213e](https://github.com/chasef07/abita_s2s/commit/514213e8f76ef74e6dc12fdefcd1ed16dcbbdf0d))
* remove unsupported transfer interruption override ([#61](https://github.com/chasef07/abita_s2s/issues/61)) ([51feb10](https://github.com/chasef07/abita_s2s/commit/51feb101c57ee2855f54a67bffadb5c1416cf157))

## [0.6.3](https://github.com/chasef07/abita_s2s/compare/v0.6.2...v0.6.3) (2026-09-21)


### Bug Fixes

* preserve completed registration state for scheduling ([#54](https://github.com/chasef07/abita_s2s/issues/54)) ([7bacbff](https://github.com/chasef07/abita_s2s/commit/7bacbff08eb75fa1d1752bc3a932a171e458258f))

## [0.6.2](https://github.com/chasef07/abita_s2s/compare/v0.6.1...v0.6.2) (2026-09-20)


### Bug Fixes

* consume middleware-owned insurance and scheduling outcomes ([#52](https://github.com/chasef07/abita_s2s/issues/52)) ([d3a5bf6](https://github.com/chasef07/abita_s2s/commit/d3a5bf6abe67dfc5467c98707d81cb58a9140e76))

## [0.6.1](https://github.com/chasef07/abita_s2s/compare/v0.6.0...v0.6.1) (2026-09-20)


### Bug Fixes

* fence stale call operations and recover transfer deadlines ([#49](https://github.com/chasef07/abita_s2s/issues/49)) ([08f838a](https://github.com/chasef07/abita_s2s/commit/08f838ab2484213e1e937e86e9694e1b5f5c401c))
* **scheduling:** use chart insurance for existing patients ([#48](https://github.com/chasef07/abita_s2s/issues/48)) ([c7c4ef1](https://github.com/chasef07/abita_s2s/commit/c7c4ef149f99927b8edf30952087df468b718351))

## [0.6.0](https://github.com/chasef07/abita_s2s/compare/v0.5.3...v0.6.0) (2026-09-20)


### Features

* add warm time-aware office greetings ([#46](https://github.com/chasef07/abita_s2s/issues/46)) ([1dd7467](https://github.com/chasef07/abita_s2s/commit/1dd7467f8b4fe1121cd04ac171853c9cb296141d))

## [0.5.3](https://github.com/chasef07/abita_s2s/compare/v0.5.2...v0.5.3) (2026-09-18)


### Bug Fixes

* **scheduling:** remove dedicated hospital intake fields ([#42](https://github.com/chasef07/abita_s2s/issues/42)) ([50982ed](https://github.com/chasef07/abita_s2s/commit/50982ed6eb7495a35ec1f9af975b5b66a4a739bb))
* simplify tool contracts and bound availability retries ([#41](https://github.com/chasef07/abita_s2s/issues/41)) ([5228b3d](https://github.com/chasef07/abita_s2s/commit/5228b3d93d65347fd228007b4856c921f4c7f654))

## [0.5.2](https://github.com/chasef07/abita_s2s/compare/v0.5.1...v0.5.2) (2026-09-18)


### Bug Fixes

* clarify appointment availability responses ([#39](https://github.com/chasef07/abita_s2s/issues/39)) ([d3a8f93](https://github.com/chasef07/abita_s2s/commit/d3a8f9318b6bd36b49e98a50c67a37c46ef5e1ea))
* **insurance:** use acceptance as registration permission ([#38](https://github.com/chasef07/abita_s2s/issues/38)) ([460380a](https://github.com/chasef07/abita_s2s/commit/460380a952685cdeecbadeaf4bf472a908414355))

## [0.5.1](https://github.com/chasef07/abita_s2s/compare/v0.5.0...v0.5.1) (2026-09-18)


### Bug Fixes

* simplify new patient intake and silence internal narration ([#36](https://github.com/chasef07/abita_s2s/issues/36)) ([eb6e5e9](https://github.com/chasef07/abita_s2s/commit/eb6e5e9494db78e79c4fee898445274b536578cc))

## [0.5.0](https://github.com/chasef07/abita_s2s/compare/v0.4.1...v0.5.0) (2026-09-17)


### Features

* **insurance:** consume authoritative middleware decisions ([#34](https://github.com/chasef07/abita_s2s/issues/34)) ([5b9f75e](https://github.com/chasef07/abita_s2s/commit/5b9f75eb880f1c85e6c80d58ece0a0b4f4d26e57))


### Bug Fixes

* **scheduling:** consume middleware metadata and reschedule receipts ([#33](https://github.com/chasef07/abita_s2s/issues/33)) ([2e87765](https://github.com/chasef07/abita_s2s/commit/2e877651bb3f08a4410afae0d2712fe27eea2834))

## [0.4.1](https://github.com/chasef07/abita_s2s/compare/v0.4.0...v0.4.1) (2026-09-17)


### Bug Fixes

* **identity:** consume middleware-owned patient resolution ([#31](https://github.com/chasef07/abita_s2s/issues/31)) ([2c955da](https://github.com/chasef07/abita_s2s/commit/2c955dafe5b9695e959ff46c7fe56b01f3b6d170))

## [0.4.0](https://github.com/chasef07/abita_s2s/compare/v0.3.6...v0.4.0) (2026-09-17)


### Features

* **evals:** judge production calls with built-in LiveKit judges ([#28](https://github.com/chasef07/abita_s2s/issues/28)) ([8de3e4d](https://github.com/chasef07/abita_s2s/commit/8de3e4d648d5aae6c27359887391f0f9eca9bd14))


### Bug Fixes

* correct booking replay and streamline Sofia call startup ([#30](https://github.com/chasef07/abita_s2s/issues/30)) ([87dd8f9](https://github.com/chasef07/abita_s2s/commit/87dd8f9878ba24dcb4f60035fe12c0a1b26e8574))

## [0.3.6](https://github.com/chasef07/abita_s2s/compare/v0.3.5...v0.3.6) (2026-09-16)


### Bug Fixes

* **scheduling:** align appointment workflows and tool results ([#24](https://github.com/chasef07/abita_s2s/issues/24)) ([8ecbd81](https://github.com/chasef07/abita_s2s/commit/8ecbd81f08c3df3d4454eaeb7c49d6928c880160))
* simplify patient lookup and scheduling ownership ([#26](https://github.com/chasef07/abita_s2s/issues/26)) ([67487bc](https://github.com/chasef07/abita_s2s/commit/67487bcb79513d0c1dd061c50af8b95c9d6d44bf))

## [0.3.5](https://github.com/chasef07/abita_s2s/compare/v0.3.4...v0.3.5) (2026-09-16)


### Bug Fixes

* clarify office knowledge workflow and tool responses ([#23](https://github.com/chasef07/abita_s2s/issues/23)) ([d769aba](https://github.com/chasef07/abita_s2s/commit/d769aba67c4a3fb03ff559961823c74c6b0208e7))
* refine thinker prompt for one-offer staff transfers ([#21](https://github.com/chasef07/abita_s2s/issues/21)) ([b0eeefd](https://github.com/chasef07/abita_s2s/commit/b0eeefd41def2c794f0089a3bd587256c0254c49))

## [0.3.4](https://github.com/chasef07/abita_s2s/compare/v0.3.3...v0.3.4) (2026-09-16)


### Bug Fixes

* align availability contracts and simplify voice workflows ([#20](https://github.com/chasef07/abita_s2s/issues/20)) ([ff3dce3](https://github.com/chasef07/abita_s2s/commit/ff3dce3685e8c0d80ef047a3b17f073dd84f05f6))
* **patient:** use phone lookup context for existing patient resolution ([#18](https://github.com/chasef07/abita_s2s/issues/18)) ([efb0720](https://github.com/chasef07/abita_s2s/commit/efb07206d8eb3e3cb90c9962262a95d784ccca09))

## [0.3.3](https://github.com/chasef07/abita_s2s/compare/v0.3.2...v0.3.3) (2026-09-15)


### Bug Fixes

* version prompt and eval bundles only when content changes ([#16](https://github.com/chasef07/abita_s2s/issues/16)) ([2c81d0a](https://github.com/chasef07/abita_s2s/commit/2c81d0a4a99f1cb6ff9fabe6df089f871a86a04d))

## [0.3.2](https://github.com/chasef07/abita_s2s/compare/v0.3.1...v0.3.2) (2026-09-15)


### Bug Fixes

* use relative LiveKit deployment config path ([dcf412a](https://github.com/chasef07/abita_s2s/commit/dcf412a8f659c282258f3fa99198083521e17e14))

## [0.3.1](https://github.com/chasef07/abita_s2s/compare/v0.3.0...v0.3.1) (2026-09-15)


### Bug Fixes

* explicitly select LiveKit deployment agent ([c3f6d91](https://github.com/chasef07/abita_s2s/commit/c3f6d91cd9ab671160bfbd0668d182e357e344df))

## [0.3.0](https://github.com/chasef07/abita_s2s/compare/v0.2.0...v0.3.0) (2026-09-15)


### Features

* add authenticated staff task delivery ([d6cbdf8](https://github.com/chasef07/abita_s2s/commit/d6cbdf87331de35525eb659f2285fb9bba0935d0))
* add first-name and DOB patient resolution ([d651920](https://github.com/chasef07/abita_s2s/commit/d651920159118b9ef8d5d7c6c604ad8a1b434bb4))
* add LiveKit releases and native call reporting ([#10](https://github.com/chasef07/abita_s2s/issues/10)) ([4d0ab87](https://github.com/chasef07/abita_s2s/commit/4d0ab8770bcf3071903a8530b84f1d93601d155e))
* add Product-backed office knowledge search ([7cc16cb](https://github.com/chasef07/abita_s2s/commit/7cc16cb4959f0bf5b79e983b3aea34c3ef418f0d))
* add production office routing and profile-based greetings ([29c684c](https://github.com/chasef07/abita_s2s/commit/29c684c694b2437382ad9a0351b04bdfbae59259))
* add typed call state and patient lookup guards ([cb2634e](https://github.com/chasef07/abita_s2s/commit/cb2634e30bdffa9656d1dea172e86c3aafbfbcc8))
* define identity-bound insurance acceptance contract ([e9a3512](https://github.com/chasef07/abita_s2s/commit/e9a3512e56650b1e646bd26195114089cbef41ff))
* migrate appointment scheduling with safe mutation receipts ([2c0fc69](https://github.com/chasef07/abita_s2s/commit/2c0fc69bb3ff47891e90dbd51317d6e7bf846803))
* migrate appointment scheduling with safe mutation receipts ([2c0fc69](https://github.com/chasef07/abita_s2s/commit/2c0fc69bb3ff47891e90dbd51317d6e7bf846803))
* migrate appointment scheduling with safe mutation receipts ([6220bdf](https://github.com/chasef07/abita_s2s/commit/6220bdf66eb23f47eb3f1b5beec2bf8ac6c87eef))
* migrate insurance checks and patient registration ([a7687e4](https://github.com/chasef07/abita_s2s/commit/a7687e4e4ff0c840651ccee4cfbe238efbe2dda7))
* migrate insurance checks and patient registration ([a7687e4](https://github.com/chasef07/abita_s2s/commit/a7687e4e4ff0c840651ccee4cfbe238efbe2dda7))
* migrate insurance checks and patient registration safely ([392d945](https://github.com/chasef07/abita_s2s/commit/392d945a7b30571279485f731d90fe2f1f3d0b2a))
* migrate safe call transfer and completion tools ([028f460](https://github.com/chasef07/abita_s2s/commit/028f46045e74f1cbdb152b32f3906305ded36d2f))


### Bug Fixes

* preserve handoff configuration and returning-patient scheduling ([#7](https://github.com/chasef07/abita_s2s/issues/7)) ([4296f3b](https://github.com/chasef07/abita_s2s/commit/4296f3b74dc26dbb879c12e5b58408f1e8ee31e3))
* refresh insurance references before subsequent changes ([a051251](https://github.com/chasef07/abita_s2s/commit/a05125137e7c756f07d6a9e5458fc4dcd3156095))
* require verified visit type before rescheduling ([74b0107](https://github.com/chasef07/abita_s2s/commit/74b0107e545306ef51a6cf59d6a60ea97b37605d))
