# Changelog



<a name="1.8.1"></a>
## 1.8.1 (2026-12-05)

### Added

- ✅ (thumbnail): Add S3 storage tests with moto [[7624c84](https://github.com/dd/Meringue/commit/7624c848587573a0b0b3fdd650c01f15ae1e0d76)]

### Changed

- ♻️ (core): Move S3 storage check to core utils [[70b2e5a](https://github.com/dd/Meringue/commit/70b2e5accf11119b2813005b48d38fa5118922bc)]

### Fixed

- 💚 (thumbnail): Fix templatetags test on Django &lt; 4.2 [[b4a134a](https://github.com/dd/Meringue/commit/b4a134a4e0e2948fdfea3da3effed9d25b37fa25)]
- 🐛 (protected): Support S3 storages in protected file view [[ce00d9b](https://github.com/dd/Meringue/commit/ce00d9b235e063fd17edaba62d8065ad24bc4ba8)]
- 🐛 (thumbnail): Support FieldFile in thumbnail template filter [[50c890e](https://github.com/dd/Meringue/commit/50c890e3e63ea7f127eaf579e309ebdb01620493)]

### Miscellaneous

-  Merge pull request [#31](https://github.com/dd/Meringue/issues/31) from dd/next [[858841e](https://github.com/dd/Meringue/commit/858841e3122badef0c2d95e0a923001dbab99559)]
-  Merge pull request [#30](https://github.com/dd/Meringue/issues/30) from dd/dev [[40685c8](https://github.com/dd/Meringue/commit/40685c8317dd031441dee528d521472ab1d2ce25)]
- 📝 (docs): Describe S3 support for thumbnail filter and storage [[2895c4e](https://github.com/dd/Meringue/commit/2895c4e099f88209c520107a88ca3250bede623f)]
- 🏷️ (thumbnail): Add types for default thumbnailer and image classes [[c77a476](https://github.com/dd/Meringue/commit/c77a4766a2e9c7e03d85857c23c52db05d8a46d0)]


<a name="1.8.0"></a>
## 1.8.0 (2026-12-04)

### Added

- ✨ (core): Register translations for child models of translated models [[0bd8e69](https://github.com/dd/Meringue/commit/0bd8e690216deebdc5546dc753d708cda498d2b6)]

### Changed

- 🔧 (tests): Update tests migrations [[fce7bb1](https://github.com/dd/Meringue/commit/fce7bb11cbdc32f180247c056fe192ce90077204)]

### Fixed

- 💚 (CI/CD): Push gh-pages without checkout in docs deploy [[0b22bb7](https://github.com/dd/Meringue/commit/0b22bb738608a9e7e862168b38778643ce4d8c0e)]
- 💚 (CI/CD): Don&#x27;t start workflows for release commits, fix Codecov re-runs [[dcc4c59](https://github.com/dd/Meringue/commit/dcc4c59d2d0bfb983949bec840cda97ac47b14fb)]

### Miscellaneous

-  Merge pull request [#29](https://github.com/dd/Meringue/issues/29) from dd/next [[f34d510](https://github.com/dd/Meringue/commit/f34d51070bd7ab3de33411e14f7350a3b6326f8e)]
-  Merge pull request [#28](https://github.com/dd/Meringue/issues/28) from dd/feature/translate-inherited [[2143334](https://github.com/dd/Meringue/commit/214333428793a3f9f5ef6ca7f69f2f8590b4a0b3)]


<a name="1.7.1"></a>
## 1.7.1 (2026-12-02)

### Fixed

- 🐛 (thumbnail): Restore the default dummy image [[116d335](https://github.com/dd/Meringue/commit/116d33582a47b51f5503006a3353ba54e4afcf77)]
- 💚 (CI/CD): Fix release tags, required checks and branch sync [[4177e36](https://github.com/dd/Meringue/commit/4177e36e1fcce8f5b9ac29f12c1fdc8f41021e4b)]

### Miscellaneous

-  Merge pull request [#27](https://github.com/dd/Meringue/issues/27) from dd/dev [[0ef47a0](https://github.com/dd/Meringue/commit/0ef47a0b48e4839ab2af943a3aa672720008294a)]
-  Merge pull request [#26](https://github.com/dd/Meringue/issues/26) from dd/dependabot/github_actions/dot-github/workflows/pypa/gh-action-pypi-publish-1.14.3 [[39be1b4](https://github.com/dd/Meringue/commit/39be1b43bd9fb7a11da9f2b965dc57307a178ddf)]
-  Bump pypa/gh-action-pypi-publish in /.github/workflows [[c464bed](https://github.com/dd/Meringue/commit/c464bed79ea617c7010c4e02f36ff4a14843649a)]


<a name="1.7.0"></a>
## 1.7.0 (2026-12-02)

### Added

- ✨ (thumbnail): Add THUMBNAIL_DUMMYIMAGE_URL setting [[ae830cf](https://github.com/dd/Meringue/commit/ae830cfeb76f992634b6c451bbb3efbbb705f352)]
- ✨ (thumbnail): Make the dummy image url helper public [[c66952f](https://github.com/dd/Meringue/commit/c66952fcf1e0976595aed5f10989822779311e92)]
- ✨ (thumbnail): Return dummy image while thumbnail is made by another process [[ccdfaac](https://github.com/dd/Meringue/commit/ccdfaac8bbd71e15d9e5431406de147845d646a1)]
- ✅ Add tests for uncovered source, api utils and settings code [[43a00cf](https://github.com/dd/Meringue/commit/43a00cfc7a5fd8974ef522f15162cea3065bbede)]
- ✅ (core): Add frontend_link error and filter tests [[e95de11](https://github.com/dd/Meringue/commit/e95de114f75cf77248dd84b441d8f9bfa384dd26)]
- ✨ (core): Add add_params_to_url util and template filter [[f80fc4c](https://github.com/dd/Meringue/commit/f80fc4c864007b666fff3ae67acc28a70a94905b)]
- ✨ (thumbnail): Support remote storages in DRF image fields [[59c5942](https://github.com/dd/Meringue/commit/59c5942c721b9b608b260d71c9752b907fa94771)]
- ✨ (thumbnail): Read sources through storage, add S3 support and optional cache [[34b17e7](https://github.com/dd/Meringue/commit/34b17e723dd9c761d2dc17ad78855f146d0c596a)]
- ✨ (core): Add frontend_link template tag [[b4cbd99](https://github.com/dd/Meringue/commit/b4cbd99439b2d35b34152b536c820e5cbbada945)]

### Changed

- ♻️ (thumbnail): Detect source format in ThumbnailSource [[5b1350c](https://github.com/dd/Meringue/commit/5b1350c4edc139590b1b8c19bd62abf54a9485dd)]
- ⬆️ (docs): Upgrade mkdocstrings to 1.0.8 [[12a3093](https://github.com/dd/Meringue/commit/12a3093d0804e0e751fb2cdcdaa4bff13565881c)]
- 🔧 Update mailmap [[a33a8c4](https://github.com/dd/Meringue/commit/a33a8c42a26c6c3077281a44b289a7e1108fdb55)]
- 🔧 Update gitignore [[714f1e7](https://github.com/dd/Meringue/commit/714f1e7bd9f15575bd5be2391b2f9a080a8a7d81)]

### Removed

- 🔥 (core): Remove unreachable check in advisory lock args [[ceff64a](https://github.com/dd/Meringue/commit/ceff64a7abfcfcc609eb01205cc51928727e9c85)]

### Fixed

- 💚 (CI/CD): Run tests on pull requests to next [[cf4227f](https://github.com/dd/Meringue/commit/cf4227f9fd7b382b4f7675d5be231e986d371015)]
- 💚 (CI/CD): Pin Django minor versions in test matrix, add Django 6.1 and DRF 3.18 [[204e130](https://github.com/dd/Meringue/commit/204e1303132377a62b55bbe40870d2ef6cb5a0a4)]
- 🐛 (thumbnail): Read default storage options from settings, run storage tests on all Django versions [[d95f2e9](https://github.com/dd/Meringue/commit/d95f2e9c979b76a2320e1d614cc7dbf1986c8122)]
- 🐛 (thumbnail): Fix thumbnail storage for django-storages S3 [[bc729e1](https://github.com/dd/Meringue/commit/bc729e13a6a84f44dded2a5df319a698c3c8fa97)]
- 💚 (CI/CD): Build docs from the released branch [[b26cb4d](https://github.com/dd/Meringue/commit/b26cb4d88f2e3789135639954db1983f3621a9c5)]

### Miscellaneous

-  Merge pull request [#25](https://github.com/dd/Meringue/issues/25) from dd/next [[e205f34](https://github.com/dd/Meringue/commit/e205f3402d1b26f2dedf47ca9f19c1edafef1d67)]
-  Merge branch &#x27;next&#x27; of github.com:dd/Meringue into next [[5856863](https://github.com/dd/Meringue/commit/5856863ddbcda66b284c9ee6bd8879694c466ecd)]
- 🥅 (thumbnail): Return dummy image on any thumbnail error [[d552207](https://github.com/dd/Meringue/commit/d5522071a03d0ca12d32806c019dd7710080959b)]
-  Merge branch &#x27;dev&#x27; into next [[9d15adf](https://github.com/dd/Meringue/commit/9d15adf4a4676c6011a58157885746148521d104)]
-  Merge remote-tracking branch &#x27;origin/master&#x27; into dev [[8312dd2](https://github.com/dd/Meringue/commit/8312dd2b9075ba49637ed9487decd9f8589226f6)]
-  Merge branch &#x27;next&#x27; of github.com:dd/Meringue into next [[dd3c10a](https://github.com/dd/Meringue/commit/dd3c10a78ad0dd777d28ba45f59cf2935e6b7289)]
-  Merge pull request [#23](https://github.com/dd/Meringue/issues/23) from dd/feature/s3 [[46b8321](https://github.com/dd/Meringue/commit/46b8321f0bec58e86dce4213e9ac467963ff732a)]


<a name="1.6.0"></a>
## 1.6.0 (2026-07-09)

### Added

- ✨ (core): Add pg_advisory_xact_lock [[2e71888](https://github.com/dd/Meringue/commit/2e71888c3e9776ee83ecf109be6240d922a27071)]

### Changed

- 🚨 (chore): Linting [[bfbee53](https://github.com/dd/Meringue/commit/bfbee53a181a580818ff22c64ab230a43883c49f)]

### Miscellaneous

-  Merge pull request [#22](https://github.com/dd/Meringue/issues/22) from dd/dev [[78b59de](https://github.com/dd/Meringue/commit/78b59de048c55b6c46c6edd99a8c8aef81d0a5c9)]
- 📝 (docs): Update docs [[38965a1](https://github.com/dd/Meringue/commit/38965a13133299200dc09d358097c28b29aed6fc)]
- 🗑️ (core): Deprecate legacy crypt helpers [[933de8e](https://github.com/dd/Meringue/commit/933de8e272996f6f37d8306e19c02a6fa52219d5)]


<a name="1.5.1"></a>
## 1.5.1 (2026-07-07)

### Changed

- ♻️ (thumbnail): Improve oxipng options configuration [[d08ed05](https://github.com/dd/Meringue/commit/d08ed05f304ba67cd10484af267666a5acfb9bf4)]

### Miscellaneous

- 📝 (thumbnail): Add default optimizer description to docs [[775f5bd](https://github.com/dd/Meringue/commit/775f5bdb3de6d601e2719e6d9b84179bfc89ab02)]


<a name="1.5.0"></a>
## 1.5.0 (2026-07-07)

### Added

- ✨ (thumbnail): Add default optimzer function [[edd21ca](https://github.com/dd/Meringue/commit/edd21cafafc081372658cd76f5ecab856179fcb2)]
- ✨ (thumbnail): Add image optimization hook [[68db3d5](https://github.com/dd/Meringue/commit/68db3d58fab1c9fd887b386db3eab1ecf85d09fa)]

### Miscellaneous

- 📝 (docs): Update changelog [[dc93a13](https://github.com/dd/Meringue/commit/dc93a13a71691f81dfb778699c4e47220869c712)]


<a name="1.4.2"></a>
## 1.4.2 (2026-07-06)

### Fixed

- 🐛 (thumbnail): Fix thumbnail storage names compatibility [[3355286](https://github.com/dd/Meringue/commit/33552866cb291b5cc7340eb609ecc69b123c49ed)]

### Miscellaneous

- 📝 (docs): Update changelog [[bdd0a70](https://github.com/dd/Meringue/commit/bdd0a70f57ed6763179fad316bfbfe2d70b48540),[3b9e503](https://github.com/dd/Meringue/commit/3b9e503012fb029a848e8e1735e8a1e373936839)]


<a name="1.4.1"></a>
## 1.4.1 (2026-05-23)

### Changed

- 🔧 (CI/CD): Update release note config [[8b7f50b](https://github.com/dd/Meringue/commit/8b7f50b3e4ecb400f6ef5c3ce20fb2c7ae5dacbe)]
- 🔧 (CI/CD): Upgrade versions of actions [[aca2a61](https://github.com/dd/Meringue/commit/aca2a6181907403d4e380f3481603a79343525e0)]

### Fixed

- 🐛 (docs): Fix deploy docs [[5c12e92](https://github.com/dd/Meringue/commit/5c12e9260c94f62ac9b1b054179fc6946dbf7011)]

### Miscellaneous

- 📝 (docs): Update Changelog [[682d38e](https://github.com/dd/Meringue/commit/682d38e26d151feab274110fe502e9469e56bf78)]


<a name="1.4.0"></a>
## 1.4.0 (2026-05-22)

### Added

- ✨ (thumbnail): Add thumbnail package [[`cd6f9ea`](https://github.com/dd/Meringue/commit/cd6f9eae1d5cbe98430846e4f31298cfe6473744),[`c2bb716`](https://github.com/dd/Meringue/commit/c2bb71640360431b288637364fa82f37e9cc8969),[`972db97`](https://github.com/dd/Meringue/commit/972db97faa9163190b822b40526b0991ba2176c9),[`9a494a5`](https://github.com/dd/Meringue/commit/9a494a5959a321840f7411cb7838f5ae5b904d12)]
- ✅ (conf): Change test dublicate for new test [[`b5028ee`](https://github.com/dd/Meringue/commit/b5028ee476a76fed59e7798db20eec3911f4e62f)]

### Changed

- ⚡ (CI/CD): Improve docs build [[`b874484`](https://github.com/dd/Meringue/commit/b8744849a24a265cc6d1ba541a1fda992b61f123)]
- ⬆️ (project): Add more reqs versions and upgrade tests matrix [[`f71ec1c`](https://github.com/dd/Meringue/commit/f71ec1cd6f0ce9413262b12e033b9e7cc7def2fa)]
- 🔧 (CI/CD): Update release title [[`793a5e9`](https://github.com/dd/Meringue/commit/793a5e9619586c2f79222a4b4a898b42d53c57b6)]
- 🔧 (CI/CD): Upate release workflow [[`3d96278`](https://github.com/dd/Meringue/commit/3d962782cbee48b627fa2508b0551b911def20fa)]

### Fixed

- ✏️ (conf): Fix attribute name [[`2645d2d`](https://github.com/dd/Meringue/commit/2645d2d7570e3a75c58c158e6c4cc6d949dbc467)]
- ✏️ (core): Fix typos [[`213b168`](https://github.com/dd/Meringue/commit/213b168576f2d385f6f41901380fa7eb917b1b0d)]

### Miscellaneous

- 🩹 (protected): Access only for file fields [[`e46ee62`](https://github.com/dd/Meringue/commit/e46ee623913d1780def7d0fbc124d0d9f091c5ce)]
- 🩹 (conf): Fix annotations types [[`665ad89`](https://github.com/dd/Meringue/commit/665ad89eb4cbeea5229bb3bd0a7102112b391eb8)]
- 🩹 (api): Change error type [[`5a952c9`](https://github.com/dd/Meringue/commit/5a952c9c5f88153469c03b65688bbf122513d2ba)]
- 📝 (docs): Update Changelog [[`b9d39d6`](https://github.com/dd/Meringue/commit/b9d39d6a6b69bbb79e3df4a347a150e1cc8b5169)]


<a name="1.3.6"></a>
## 1.3.6 (2026-05-22)

### Changed

- 🔧 (CI/CD): Update start test and send data to codecov [[`858bf02`](https://github.com/dd/Meringue/commit/858bf029531c83c0f9caf3196d21ad982da4074a)]


<a name="1.3.5"></a>
## 1.3.5 (2026-05-22)

### Changed

- 🔧 (CI/CD): Fix check tests results for PR [[`a8abece`](https://github.com/dd/Meringue/commit/a8abecea929ae768248ac76b5eced1a9610382e5)]

### Fixed

- 🐛 (CI/CD): Fix tests workflow for old Django [[`692d4ab`](https://github.com/dd/Meringue/commit/692d4ab35459cbc2e1817cd948970a916bc0a255),[`f232c78`](https://github.com/dd/Meringue/commit/f232c78a5568778a494922167aaf4f39964ba3ea),[`862263f`](https://github.com/dd/Meringue/commit/862263f6a57ef64d6fc75c94f04d437522b64290)]
- 🐛 (CI/CD): Fix versions and release note in release workflow [[`8861d47`](https://github.com/dd/Meringue/commit/8861d47e8f273d7cd94dce9bfd93465dbf030940)]

### Miscellaneous

- 📝 (docs): Update Changelog [[`1b30529`](https://github.com/dd/Meringue/commit/1b30529f07ace06b62b8f2652e727443751dfc06)]


<a name="1.3.4"></a>
## 1.3.4 (2026-05-21)

### Changed

- ♻️ (thumbnail): Little refactor thumbnail package [[`ac5cc37`](https://github.com/dd/Meringue/commit/ac5cc3784d7151d46475e26e87e08f2050deb709)]
- 🔧 (CI/CD): Update release workflow [[`d4f904f`](https://github.com/dd/Meringue/commit/d4f904f4ae37b14980241d60ddb1963af0121345),[`2c165e6`](https://github.com/dd/Meringue/commit/2c165e67f9919b5dd78ca1618be60b9cab8629e9),[`1a389ca`](https://github.com/dd/Meringue/commit/1a389ca1848d74535f422b4ecded682b2cbf80db),[`9508714`](https://github.com/dd/Meringue/commit/9508714e7de59b3a288dc05bfd758d4e8bcbbf72),[`6316a51`](https://github.com/dd/Meringue/commit/6316a51426ab4f611d5456f972ce88a99f4e6d01),[`d948d29`](https://github.com/dd/Meringue/commit/d948d295a614620bc287d18f67b1c017d8d4ebda)]
- 🔧 (CI/CD): Update workflows [[`77c9235`](https://github.com/dd/Meringue/commit/77c9235c1713921a2783ab36621b27cfe54b185f)]

### Fixed

- 🐛 (CI/CD): Fix tests workflow [[`674c668`](https://github.com/dd/Meringue/commit/674c6687e3317e383bd887aeef50a2a2b3818fae),[`3eb7695`](https://github.com/dd/Meringue/commit/3eb7695dd79c0a73e1034ae9d77fc091a0b07a60),[`596dbf4`](https://github.com/dd/Meringue/commit/596dbf42bf6ba4b7e761e95f8bda71c277511754),[`21a583d`](https://github.com/dd/Meringue/commit/21a583d87c3fe789b63f5556c902765369816a8a),[`c943a5d`](https://github.com/dd/Meringue/commit/c943a5de77e9ae5f2c4ad0bbc7c645afa904e255),[`76e8595`](https://github.com/dd/Meringue/commit/76e859593e3cb564a37c902f5022452215a0ff8d),[`2840655`](https://github.com/dd/Meringue/commit/2840655987433624ba2f3962bab1e9b641035cf6),[`33cce91`](https://github.com/dd/Meringue/commit/33cce91a374ad7b229e6d9e3761cee6e904ebaa0),[`e3d82ee`](https://github.com/dd/Meringue/commit/e3d82ee6fa594afab69be76484bba5efd00e837e)]
- 🐛 (CI/CD): Update workflow action version [[`2cced3e`](https://github.com/dd/Meringue/commit/2cced3efa6dc06d189922c933cddc05cdf36e74f),[`33dc6b1`](https://github.com/dd/Meringue/commit/33dc6b1891392f42bb072e6b2e14db6753cac302)]
- 🐛 (thumbnail): Fixes and typos [[`02fa706`](https://github.com/dd/Meringue/commit/02fa70632fa724743cdd5a0a11e65e0c1582d8e6)]

### Miscellaneous

- 📝 (docs): Update Changelog and Contributing [[`74eed99`](https://github.com/dd/Meringue/commit/74eed99d1f4264a1b69f03c171484236fac0a393)]


<a name="1.3.3"></a>
## 1.3.3 (2025-04-07)

### Changed

- 🔧 (CI/CD): Reconfigure releases and tests workflows [[`f97c684`](https://github.com/dd/Meringue/commit/f97c68456a7c9e7527d224a5dc23ee3941180fc2), [`678b7d4`](https://github.com/dd/Meringue/commit/678b7d450c407f3d0f5fc652e07520ac91e01894), [`6d9bae4`](https://github.com/dd/Meringue/commit/6d9bae45766413633503e2ae78f50a9280c74b91), [`af0601b`](https://github.com/dd/Meringue/commit/af0601bb95caac19d2769545c52ffd4291a8e7aa)]


<a name="1.3.2"></a>
## 1.3.2 (2025-04-04)

### Miscellaneous

- 🚧 (CI/CD): Try to fix auto build [[`bcf5688`](https://github.com/dd/Meringue/commit/bcf568800bb2f65133b8d6b90986a9510b11f854),[`a9fc1d5`](https://github.com/dd/Meringue/commit/a9fc1d5f8b27fe2cd4b74d8810808f1266fab6ea),[`9665162`](https://github.com/dd/Meringue/commit/966516206462c8f83dec964a8af8ff339ae5c778),[`40e31ee`](https://github.com/dd/Meringue/commit/40e31eefd367c479225985ff5050e5c07d89ad83)]


<a name="1.3.1"></a>
## 1.3.1 (2025-04-04)

### Miscellaneous

- 🔧 (CI/CD): Reconfigure docs workflow - deploy after release [[`fc5bbe1`](https://github.com/dd/Meringue/commit/fc5bbe1549d41e48cc7f3581a5f419c9b55f7376),[`3401dfe`](https://github.com/dd/Meringue/commit/3401dfec5ca81964ef3d8240ff4cfd02c79ec44f),[`debbc19`](https://github.com/dd/Meringue/commit/debbc19ed34abd3ffacaf89115824a248cc51b71),[`4580057`](https://github.com/dd/Meringue/commit/458005795c0b637ab5dae93ca4c71a63e5623e2f)]
- 🩹 (docs): Hack to change license badge [[`32ff579`](https://github.com/dd/Meringue/commit/32ff579903de1f55aad99eae060fd0a3537751cc)]


<a name="1.3.0"></a>
## 1.3.0 (2025-04-03)

### Added

- ✨ (core): Added PgAdvisoryLock context manager [[`f041076`](https://github.com/dd/Meringue/commit/f0410764014e648e011af39d8147d46ce4b1b410),[`aa50861`](https://github.com/dd/Meringue/commit/aa50861643833b3ef26edb049b0f7169099ae27e),[`73fd738`](https://github.com/dd/Meringue/commit/73fd7388261d95467653e0150bda7909292408dc)]
- 🔊 (CI/CD): Add more logs [[`54006c9`](https://github.com/dd/Meringue/commit/54006c9b08ca7b3ffa4ce640cf4efe9cb1474cc6),[`c70b125`](https://github.com/dd/Meringue/commit/c70b125910b9c72238a4871fa381c06c2d30c671),[`4c7eafa`](https://github.com/dd/Meringue/commit/4c7eafa225f5e20be2bdd631b78e20b151ef8bb2)]

### Changed

- 🚨 (lint): Code linting [[`4a625bd`](https://github.com/dd/Meringue/commit/4a625bde337d369f83e6aa9b64b2becff808808e)]
- 🔧 (lint): Updated linter config [[`cf8ffa3`](https://github.com/dd/Meringue/commit/cf8ffa3a1553e388c2a7b75fae41c3d17dd9e7c0)]
- ⬆️ (reqs): Update dependencies [[`5b0b88e`](https://github.com/dd/Meringue/commit/5b0b88e234a92630569d2588ef84ecdbdff6166f),[`18d59ba`](https://github.com/dd/Meringue/commit/18d59bae9b129935613a84f2f067a3a3a119bc5e),[`1d292de`](https://github.com/dd/Meringue/commit/1d292de62779dda251a5cbf64c8e4f417083e179)]

### Fixed

- 🐛 (protected): Fixed serve protected files using django [[`91e3e5a`](https://github.com/dd/Meringue/commit/91e3e5a70639e53bc4930848a8603cef858850ea),[`ab2166f`](https://github.com/dd/Meringue/commit/ab2166f47d956e762a8e21e2a73501b3becfa623)]
- 🐛 (thumbnail): Fixed bugs when creating previews in MImageField and MImageSetField [[`016f553`](https://github.com/dd/Meringue/commit/016f55348fdd70f42a1b4d02f7499ae0c8958a40),[`48c4b7e`](https://github.com/dd/Meringue/commit/48c4b7ee07b7d87294aaa788925613d37192266b)]

### Miscellaneous

- 📄 (license): LGPLv3 -> MPL-2 [[`48b82d6`](https://github.com/dd/Meringue/commit/48b82d6c7752df254f8a1420237f8378166cf456),[`90e7342`](https://github.com/dd/Meringue/commit/90e7342602bada0d5d5fb950d538b15b57a79ea1)]
- 📝 (docs): Update of the documentation [[`d5e1988`](https://github.com/dd/Meringue/commit/d5e1988fcb5e9dde890cb55ad7cd66a138a3303d)]
- 🧑‍💻 (thumbnail): Initialized default values for 'dimensions' attribute in 'MImageSetField' [[`fdce90d`](https://github.com/dd/Meringue/commit/fdce90d6d0adb18f43d6a6b77ad0237ec543b068)]
-  👷 (docs): Update documentation deployment scripts [[`9e4fa9d`](https://github.com/dd/Meringue/commit/9e4fa9d8c6591716b4ceb6eb82aaef408fd306cc),[`a23767a`](https://github.com/dd/Meringue/commit/a23767a93379c0a3e7ca65de6cc32c0bcfb0cbd9),[`6f2c64a`](https://github.com/dd/Meringue/commit/6f2c64ab925d21cd11f18c1d03a7b17452df563f),[`52b86bf`](https://github.com/dd/Meringue/commit/52b86bf907c9e8e5d716a4993d0df4dba0289deb),[`b2bff7b`](https://github.com/dd/Meringue/commit/b2bff7b9b9e7fef0626d50101f5e5823edfd626a),[`ad4d38f`](https://github.com/dd/Meringue/commit/ad4d38f4dd0f970b35083de1fc4d91ccd78fa8b6),[`e662efc`](https://github.com/dd/Meringue/commit/e662efc86c1fdb99b38eabc519b11b571ab8e1e0),[`a6b8c16`](https://github.com/dd/Meringue/commit/a6b8c160dde1d9e31f290999d41cd1432e91435b),[`fb2390a`](https://github.com/dd/Meringue/commit/fb2390a666a03830800670cdb2e6a8e4b3a16b4b),[`214794c`](https://github.com/dd/Meringue/commit/214794c172bd9c62014a1fa8f2bdae9a2b638895),[`4bbac1d`](https://github.com/dd/Meringue/commit/4bbac1d0e3703aad3da5b810cebf3bbec1bea664),[`e646f2b`](https://github.com/dd/Meringue/commit/e646f2b1d63019393aeef7def5c150c115932d16),[`9ae8900`](https://github.com/dd/Meringue/commit/9ae8900c9aa43de5f52b3bedfd5a8bc657f9fe0a),[`df7bada`](https://github.com/dd/Meringue/commit/df7bada1c8aa53fd35e293d67f2b07ae8e066715),[`4884318`](https://github.com/dd/Meringue/commit/4884318e9177ed2346f47b7a690f1553fba23b03),[`cd328fe`](https://github.com/dd/Meringue/commit/cd328fefb3c1f9e7bc26f1e3fd51fb659e86c35d),[`7ba6115`](https://github.com/dd/Meringue/commit/7ba6115d71174873d8550270b99110d8cd1fb45a),[`1c6f35e`](https://github.com/dd/Meringue/commit/1c6f35e7c3e2bcec41979416f649213a9e0fea30),[`0ddc193`](https://github.com/dd/Meringue/commit/0ddc193746a29f171ca1665daca4f3ddc8910346),[`4bc84fb`](https://github.com/dd/Meringue/commit/4bc84fb9b6c65ac72330d43130593e2f775f744d),[`3f48a75`](https://github.com/dd/Meringue/commit/3f48a7562fb403be104392b8d79b10329e89bd95),[`677b8e7`](https://github.com/dd/Meringue/commit/677b8e7369701967073e83915a1731bf5d6504a8),[`0043256`](https://github.com/dd/Meringue/commit/0043256a0e977a2e1209f95f5e0e7c10bfd21561),[`19f1ded`](https://github.com/dd/Meringue/commit/19f1deda5f4903a0a9776c09a4d4b7596c19ba92),[`ca37e7a`](https://github.com/dd/Meringue/commit/ca37e7a8b7847264b3d4aa8befd0a623d3dee74e),[`d29e175`](https://github.com/dd/Meringue/commit/d29e175ae91b6d5ace9d9924976aa3ccfd0472d0),[`f83354c`](https://github.com/dd/Meringue/commit/f83354cebdcb607c521037e9421a4301709dc35e),[`b9998e7`](https://github.com/dd/Meringue/commit/b9998e7a09735a6189405a904edaa635e36401ef),[`e3e147f`](https://github.com/dd/Meringue/commit/e3e147fbca6527068eeae523982c1e7304667dca),[`5fc3361`](https://github.com/dd/Meringue/commit/5fc3361b7ad6c2f440ed4c5b9d2db7ef8a88881a),[`4117cac`](https://github.com/dd/Meringue/commit/4117caced083c6cb97a0591a98e1ab1588bf5a61),[`f693097`](https://github.com/dd/Meringue/commit/f6930975e8deef235a479894b6513d1438acb5f9),[`5b1aebc`](https://github.com/dd/Meringue/commit/5b1aebc969c3df9f9ea29a51744e71ccd6fde198),[`0ea8ff2`](https://github.com/dd/Meringue/commit/0ea8ff2ec97404e92b8f7c61871bf61775484a43),[`8e6bbf8`](https://github.com/dd/Meringue/commit/8e6bbf891e04a0c83fd61db615039074ee9e3790),[`ab51337`](https://github.com/dd/Meringue/commit/ab51337614f4b7f8cab3daa678c11f9c63de4b45),[`eb0a98c`](https://github.com/dd/Meringue/commit/eb0a98cab112116725e430fa7a22b7a0c4e41ce9),[`d752a54`](https://github.com/dd/Meringue/commit/d752a54e16c647312ad0cc9083f37394baac6d6e),[`ee0768c`](https://github.com/dd/Meringue/commit/ee0768ccba1fef1a2b930d8223977b7ee3f6a0af),[`ed0d6a0`](https://github.com/dd/Meringue/commit/ed0d6a0c15db540c8cbba19e18196b02936c4d6c),[`311a61d`](https://github.com/dd/Meringue/commit/311a61d07a511b5ae14e66a2f4cf723a29d28877),[`bd39b4d`](https://github.com/dd/Meringue/commit/bd39b4db3d5e2c18366f5d0dd1d8e44b569ed874),[`cc14d87`](https://github.com/dd/Meringue/commit/cc14d87fabe8d7a793a23f39c1bb20398fb0246e),[`77a8687`](https://github.com/dd/Meringue/commit/77a86870742b82924319c1fd881f58a104003f9b),[`8770815`](https://github.com/dd/Meringue/commit/87708157992721899df3d287f569f01532ddc723)]



<a name="1.2.0"></a>
## 1.2.0 (2024-04-07)

### Added

- ✨ (protected): Added functionality for protected files [[`7df25a1`](https://github.com/dd/Meringue/commit/7df25a1b8797e6b8ab72e010571d9612a5687d5c),[`1c2ec33`](https://github.com/dd/Meringue/commit/1c2ec3365c1ea86c893530406bd6087770459a4d),[`1994662`](https://github.com/dd/Meringue/commit/1994662f10e3f8fffcd9e09b2e8fa046454ccab2),[`50eaaeb`](https://github.com/dd/Meringue/commit/50eaaeb9d147f57f043e7e75683b69cc7b8879d1),[`e78f5a9`](https://github.com/dd/Meringue/commit/e78f5a9bb05673b5ae4d15f94c61836aeb822fca),[`36f1f5b`](https://github.com/dd/Meringue/commit/36f1f5b6d19cf7d4e7b0dcc2599db14c89a06ba7),[`a3332dc`](https://github.com/dd/Meringue/commit/a3332dc8b7fd0578e0e5fad110f76d5454c5018e),[`532c147`](https://github.com/dd/Meringue/commit/532c14739d52e62cc7c2457857a46ca95ba1005c),[`7f15cc2`](https://github.com/dd/Meringue/commit/7f15cc2b215ba4f9bfc55f9d473f65dbe6a94b5a)]
- ✨ (thumbnail): Functionality for creating thumbnails [[`76b4002`](https://github.com/dd/Meringue/commit/76b400235e330cca4894604682ff8a2316fdc76a),[`77e3180`](https://github.com/dd/Meringue/commit/77e3180c2a08b2a0ab81cdbe91b5ce34d56f4558),[`db3b97f`](https://github.com/dd/Meringue/commit/db3b97f5212a25ee9985b876d00cef79feec6bf7),[`80056a6`](https://github.com/dd/Meringue/commit/80056a6e7ee7692d633eb57d240283634cdbc27d)]
- ✨ (conf): Now can specify params with lists and dicts for import [[`1ac4770`](https://github.com/dd/Meringue/commit/1ac47709e84ee1ff69b731360a7ed05ca837ef81),[`287c027`](https://github.com/dd/Meringue/commit/287c0271cba05477480d6ac822b892d2191ab0db),[`46f936c`](https://github.com/dd/Meringue/commit/46f936ca4c966e3f5155a196238bc0acae0f2342)]
- ➕ (project): Added optional dependency for crypt utilities [[`9f69d7d`](https://github.com/dd/Meringue/commit/9f69d7df0c95c1e9c5341bf601cdea56cd29ebf3)]
- ✅ (tests): Tests Update [[`5b0666c`](https://github.com/dd/Meringue/commit/5b0666cd1d5164f41f724b3c51f659439af3928d),[`10941a8`](https://github.com/dd/Meringue/commit/10941a8979b464a4c11f59cd3d64e1c6065cf7ba),[`3b7d2a0`](https://github.com/dd/Meringue/commit/3b7d2a0d7987d8a5c1dd2ed3cb2bbd9acf868a59),[`eb822e3`](https://github.com/dd/Meringue/commit/eb822e3f8ef1c2cd6a742d0536a2dd73770d4c19),[`018ed05`](https://github.com/dd/Meringue/commit/018ed055c3022c5b0b61c0876fd58a0bc1a5740e),[`3f02334`](https://github.com/dd/Meringue/commit/3f023340c19fd239e00bbb6399bd68a076ca86c3),[`af32278`](https://github.com/dd/Meringue/commit/af322783861a2912a96206c51cf1d5ff283e5894)]

### Changed

- 🎨 (docs): Add more badges! [[`b47f096`](https://github.com/dd/Meringue/commit/b47f09634cdaa70f1945124a4e11c3d42c1b5576)]
- ♻️ (api): Updated error handler now it covers large variations of errors [[`db3c0ef`](https://github.com/dd/Meringue/commit/db3c0ef18a0ff2e1724b205ccbab62f3101e7c28)]

### Fixed

- 💚 (docs): We slightly corrected the documentation build [[`5fba766`](https://github.com/dd/Meringue/commit/5fba7668c7d95d4e3d6dce55f44564e45cf7e9c8)]
- 🐛 (docs): Correction of the documentation build [[`d406900`](https://github.com/dd/Meringue/commit/d406900cc99671fdfc80b5568af2feb86f044cd3),[`1e0a9c4`](https://github.com/dd/Meringue/commit/1e0a9c4cadd997c120a48e5b6160bb2a279587a2)]

### Miscellaneous

- 👷 (project): Script for updating changelog [[`6395ad6`](https://github.com/dd/Meringue/commit/6395ad63dba7cd1413f736e97e1f30539104f32b)]
- 👷 (buid): Updating the build system and dependency versions [[`5c8af5b`](https://github.com/dd/Meringue/commit/5c8af5b8d13ff3ff0c39c24faad123ad83ff6705)]
- 📝 (docs): Fix docs references [[`774330f`](https://github.com/dd/Meringue/commit/774330f2450c50bec636022e6b77f425b96cadf5),[`6fa656c`](https://github.com/dd/Meringue/commit/6fa656c2acb2e7cb03655b731f2c3a35c9da228f),[`d2094fe`](https://github.com/dd/Meringue/commit/d2094fec841bdcf4d61123111776962641194a2b)]
- 📝 (docs): Added model fields to the documentation. [[`3a35d7e`](https://github.com/dd/Meringue/commit/3a35d7edba05e056da7fafaab8cb4d0250db2804)]
- 👷 (gh actions): Update Action Versions [[`0b8b57d`](https://github.com/dd/Meringue/commit/0b8b57d74e5e058f6e8d4240be93a1e11b644795),[`d76721f`](https://github.com/dd/Meringue/commit/d76721fdf3d8b355e93b2346aa19a6e542316ea2)]
- 📝 (docs): Correcting links in documentation [[`c3135f1`](https://github.com/dd/Meringue/commit/c3135f1671ebba83882435a0550fd8c662d2a925)]
- 📝 (docs): Corrected the README text so that the link to the documentation is more visible [[`04efe31`](https://github.com/dd/Meringue/commit/04efe31bc2189b1092d756ac50b428cd0b910eea)]
- 📝 (docs): Documentation text update [[`8302403`](https://github.com/dd/Meringue/commit/830240379955e76efdd2dccac219e7cc7012d001)]
- 📝 (docs): Changelog update [[`1c9a601`](https://github.com/dd/Meringue/commit/1c9a601485ef923a85096f86b68a4a6a8113583d)]


<a name="1.1.0"></a>
## 1.1.0 (2023-07-28)

### Added

- ✨ (api): Added a view that applies OpenAPISchemaPatcher [[f214caf](https://github.com/dd/Meringue/commit/f214caff4ab4ac21bba54a2e5ff6711edcaff66f)]
- ✨ (api): Added OpenAPI3 object patcher [[45e40a5](https://github.com/dd/Meringue/commit/45e40a597839ba0b7beb5a2bb852482330b5f134)]
- ✨ (api): Advanced Router [[74318b3](https://github.com/dd/Meringue/commit/74318b3e4e34f246b432867237ef0b0d53ef9732)]
- ✨ (api): DRF error handler [[c5546ba](https://github.com/dd/Meringue/commit/c5546bac0f5469e7588910f5f110dec52bbfa0d8)]
- ✨ (core): Added a method to get links to the front [[3b3171f](https://github.com/dd/Meringue/commit/3b3171f87914b2eece54b15c646c9f467ff9118e)]
- ✨ (core): Functions for encryption and decryption [[011f875](https://github.com/dd/Meringue/commit/011f875c7327005e32a343eff46c0f6724a2c794)]
- ✨ (core): Universal manager for all meringue models [[59d88fd](https://github.com/dd/Meringue/commit/59d88fdda6b7cb41a518a1cf01ddbdf423a010ce),[57f1af6](https://github.com/dd/Meringue/commit/57f1af6391c43c2d0bbceeabffea4f8f4fee0fb0)]

### Changed

- 🔧 (tests): Update dependency versions for tests [[81c1ee3](https://github.com/dd/Meringue/commit/81c1ee32bfe50d6020d7da0e54e7ffa850fa5f3e)]
- 🔧 (tests): Updated dependency matrix for testing [[a61e889](https://github.com/dd/Meringue/commit/a61e889d0beb444887cd970fb7eab090879e3d40),[de9f435](https://github.com/dd/Meringue/commit/de9f4350b1d703ecb48cd9446844f8513d8f4765)]
- 🔧 (package): Upgrading dependency versions [[3a0d745](https://github.com/dd/Meringue/commit/3a0d74525ada9d8d9192bfb8f99dfa2dee7e9ab2)]
- 🔧 (github): Updated github workflows configurations [[16e2272](https://github.com/dd/Meringue/commit/16e2272d1cf5e50fbb05e6d3b3fbe109056128ff),[f48c999](https://github.com/dd/Meringue/commit/f48c9999a0b6ea88e2f817c7e87303897d8a7b4e),[0e58a15](https://github.com/dd/Meringue/commit/0e58a1501c9ba89109a3f46987b69fc40a91bbd7),[c2144ba](https://github.com/dd/Meringue/commit/c2144ba92f042903c824633712ecc22bb0a655cb),[bce9865](https://github.com/dd/Meringue/commit/bce98659cb7fdaeecc55cd836f06993912bf9399)]
- 🔧 (project): Build update [[1e0a9c4](https://github.com/dd/Meringue/commit/1e0a9c4cadd997c120a48e5b6160bb2a279587a2)]

### Miscellaneous

- 📝 (docs): Documentation update [[5873881](https://github.com/dd/Meringue/commit/5873881f94f0f476b5db653a2682877d70a04f28),[3803f69](https://github.com/dd/Meringue/commit/3803f696e9b45fc27862d770a64efb975bf63690),[8cbec19](https://github.com/dd/Meringue/commit/8cbec193da198c75690d438a479ed4687159c2de),[0a86a5a](https://github.com/dd/Meringue/commit/0a86a5af3f2d69d2b214614a100d04fcbdd86fd0),[59bd450](https://github.com/dd/Meringue/commit/59bd45066ef82e8f79e4da200768e548343e0c0b),[f483929](https://github.com/dd/Meringue/commit/f483929d295685b9867f6bbb8bd5b216afd48e4f),[6ba2fd7](https://github.com/dd/Meringue/commit/6ba2fd772f443a410736ae84c01236441690f16f),[c28409c](https://github.com/dd/Meringue/commit/c28409cd81b6e3f5f5867fd8ffaa7b88f50c0a3d),[d76721f](https://github.com/dd/Meringue/commit/d76721fdf3d8b355e93b2346aa19a6e542316ea2)]
- 📝 (docs): Updated changelog [[1964919](https://github.com/dd/Meringue/commit/19649197195929d44fbb77d6521e027062a94dc5)]


<a name="1.0.0"></a>
## 1.0.0 (2023-07-03)

### Added

- ✨ (core): Added translations [[ce3072e](https://github.com/dd/Meringue/commit/ce3072e9cece70b6833ec4dc5b89720672530d0d)]
- ✨ (core): Method for sorting elements [[6700b69](https://github.com/dd/Meringue/commit/6700b69bf62a1271099e0c53230f5d1a8cd05ffa)]

### Changed

- ♻️ (core): Refactoring simply register of fields for translation [[195bd02](https://github.com/dd/Meringue/commit/195bd0267e24efa318ddf66f07748f9e81c4fd50)]
- ♻️ (core): Tag refactoring and date period display utilities [[0f65c21](https://github.com/dd/Meringue/commit/0f65c2151394dd521cf312e8f66c9f68cf89e1b3)]
- ♻️ (core): Refactoring the copyright date tag [[29aa1f3](https://github.com/dd/Meringue/commit/29aa1f3fd4f9652f9da6996762fb599c3c11dded)]
- ♻️ (core): Refactor Mixin publications by dates [[60921ce](https://github.com/dd/Meringue/commit/60921ced5b4844d9210c0983a209041813174836)]
- ♻️ (core): Refactor Publication Mixins [[2deac17](https://github.com/dd/Meringue/commit/2deac170cfbd8af8669d47a4903fe9f5905b66ec)]
- 💬 (repo): Consolidated emails for the git log [[c40d0ac](https://github.com/dd/Meringue/commit/c40d0aceeb946302e5a355cc69ac3b174c66b6f5)]
- 🔧 (git): Added code style check when committing changes [[0715020](https://github.com/dd/Meringue/commit/0715020cb8bda07e53b129a9c45ba8bf161ad5b7)]
- 🔧 (git): Now we use gitmoji for commits [[20b5439](https://github.com/dd/Meringue/commit/20b5439364cf8e7936c94d1ccbbdf45334e18b72)]
- ♻️ (core): Refactor Upload Handlers [[be985dc](https://github.com/dd/Meringue/commit/be985dc64527bba24566a1e61edbbe69b8528eca),[a3798af](https://github.com/dd/Meringue/commit/a3798afc3c048efd1ba838acb3f447cb6bd474ba)]
- ♻️ (conf): Updated package settings [[4f50bbf](https://github.com/dd/Meringue/commit/4f50bbf003b44bf8e28a1c86da430f466214cfff),[7b0dc93](https://github.com/dd/Meringue/commit/7b0dc9309dbdf47fe8fd6e28f8ffc01cb4cabcca),[b169cbe](https://github.com/dd/Meringue/commit/b169cbeb46e4de3c038f20bdfb74782923013cc8),[0e47630](https://github.com/dd/Meringue/commit/0e47630c3da98e86ba14953b89ed4650e6127d9d)]
- 🔧 (lint): Codestyle and linter setup [[42b10d3](https://github.com/dd/Meringue/commit/42b10d3c81f37b555b6c8a90c3d79a78bd6e55f5)]
- ♻️ (refactor): Codestyle and linter [[96fb5dc](https://github.com/dd/Meringue/commit/96fb5dccc6bb8bfa42e58e196f27a737e11cd995),[e3e5d2c](https://github.com/dd/Meringue/commit/e3e5d2cda8df57d250bf56e26fc9ae178fe00ec7),[6889005](https://github.com/dd/Meringue/commit/6889005b399f9d05d3466b05593c509be543b711),[c946165](https://github.com/dd/Meringue/commit/c9461656b14307d41658655f73332df9ccecfa49),[b4aad26](https://github.com/dd/Meringue/commit/b4aad26d586eba49d40ee93666325a2bc9f0034b)]
- 🔧 (tests): Added and configured tests [[197f44d](https://github.com/dd/Meringue/commit/197f44d43fd2bb15cc4dc59ec2cc43efacd865f5),[a4a222f](https://github.com/dd/Meringue/commit/a4a222f19d7a76242d8096bfb7a529b127576ec0),[64dc6d2](https://github.com/dd/Meringue/commit/64dc6d271ed55c22fa22c44f87e3a510885bb8ed),[ff2e063](https://github.com/dd/Meringue/commit/ff2e0631fc09bb66b4ceb0387358b63c900a8637),[ec8cab6](https://github.com/dd/Meringue/commit/ec8cab68743d4c6b4cba5fb9d1429566fac4f52b),[2688f5e](https://github.com/dd/Meringue/commit/2688f5e4e007d6b6e1b981d7e7618681f5d180c5),[ae7a17c](https://github.com/dd/Meringue/commit/ae7a17cd9b30c46a21774501bc026270ed3d0195)]
- 🔧 (tests): Tests on push hook to github [[414093f](https://github.com/dd/Meringue/commit/414093f7820b330c6eaade8620e2feeca5bf2525),[f5e5ac3](https://github.com/dd/Meringue/commit/f5e5ac3401e717a3092e49f7f51d87df15c0a0c4),[fad22df](https://github.com/dd/Meringue/commit/fad22df0ede75508ca3d663cfb68de581d5c6fa0),[8b2d6e7](https://github.com/dd/Meringue/commit/8b2d6e7f581d2b67ca340dcbca2fd5ecf3ce9c3d),[05213cd](https://github.com/dd/Meringue/commit/05213cd9fbce6f7467e0eab9832ae63bb223c17e),[6fbe7ad](https://github.com/dd/Meringue/commit/6fbe7ad182a89e262842beae38c6923197df79e6),[a34e34f](https://github.com/dd/Meringue/commit/a34e34fde4eed7ce6fe7193d994d8bcdfc531435),[17a41f8](https://github.com/dd/Meringue/commit/17a41f85a5b0a22f3dde4c4458d4852f3ad52d3e),[855a7a4](https://github.com/dd/Meringue/commit/855a7a489a06aa6704ed94a7d9370b29f07a3e03),[4f03343](https://github.com/dd/Meringue/commit/4f03343b0092cfa912683013154a293b8921a716),[bab6bad](https://github.com/dd/Meringue/commit/bab6bad3e2cdde9795ea146eb1f09bbef29cf14a),[2395a7d](https://github.com/dd/Meringue/commit/2395a7d652749cf1aa84856283ee061e80102ccf)]
- 🔧 (docs): Added and initially configured mkdocs [[fa99cd4](https://github.com/dd/Meringue/commit/fa99cd431d7cf1267cf0cb4a15416d42d0eccf53),[b7cec98](https://github.com/dd/Meringue/commit/b7cec986a81dee94af659f4585154cb7d253a6cd),[53d65f0](https://github.com/dd/Meringue/commit/53d65f0eb6b9cedac10dcb43b72f44f8851071a5),[5b50423](https://github.com/dd/Meringue/commit/5b50423af97d9a88ce4d4a99d06b0e25abac3a39),[7203552](https://github.com/dd/Meringue/commit/7203552963beea54d5b2910543fc71efe7588d8f),[eaaeafa](https://github.com/dd/Meringue/commit/eaaeafa4b95a7c42dbede49c11998b45d732e108),[241f5dd](https://github.com/dd/Meringue/commit/241f5dd29d0febc6a5988185d25ae45879033bcc),[bafc88f](https://github.com/dd/Meringue/commit/bafc88f31c262d0cb6fe836f6e9ffb3d36e46634),[360c58e](https://github.com/dd/Meringue/commit/360c58e066e3ba640fef5263553e976da6da955e),[70c5a21](https://github.com/dd/Meringue/commit/70c5a2102dc46ce3fd6d3ee01fe2ff57b2f61b7d),[725df13](https://github.com/dd/Meringue/commit/725df13c125d5583d8a72b4f6adc83252eefb4ab),[4a9f1d6](https://github.com/dd/Meringue/commit/4a9f1d6310241e7a2965d5ea68c388f79c4e3ae1),[941914f](https://github.com/dd/Meringue/commit/941914f12fe4409baf3cd05b34d60cf294c7cdd8),[7eb5689](https://github.com/dd/Meringue/commit/7eb5689a24192e83869af6168c6f65ef83844c41),[9186657](https://github.com/dd/Meringue/commit/9186657a39b999e1540665f0de6b14c239eb358a)]
- 🔧 (docs): Publishing documentation in github pages [[c5a1b03](https://github.com/dd/Meringue/commit/c5a1b0364756dda9d22095ef116605ecbb59f9c7),[ac3eb62](https://github.com/dd/Meringue/commit/ac3eb6203c5cc730cf7437fa8e1feea08a820616),[1aa4afe](https://github.com/dd/Meringue/commit/1aa4afea0083248a7282ed9005d289e0da6882bf),[ac2bc72](https://github.com/dd/Meringue/commit/ac2bc72d7dd33ab7b02f5a809f46d390476bf264),[85562dc](https://github.com/dd/Meringue/commit/85562dcca067f66e03e59d53031df8ad94eb0570),[f892e78](https://github.com/dd/Meringue/commit/f892e781c2689f49192738adffb21454b743efac)]
- 🔧 (docs): Build and publication of documentation ready [[e63c170](https://github.com/dd/Meringue/commit/e63c17082271792a01462cd413ba60691c835eb3),[1f91c9c](https://github.com/dd/Meringue/commit/1f91c9c5c798725c8518fe6ee9abd826c6a18b04),[c00fa81](https://github.com/dd/Meringue/commit/c00fa81807359510f7db890d1bde1272b682f469)]

### Removed

- ➖ (build): Removed unnecessary dependencies [[26cfe6e](https://github.com/dd/Meringue/commit/26cfe6e80389b1b190c15a02af3ed2de4f0689d4)]
- ➖ (refactor): Removed old functionality and unnecessary code [[aeb164d](https://github.com/dd/Meringue/commit/aeb164d9ce2f062660182bc7a4a0da0650604bb5),[e486871](https://github.com/dd/Meringue/commit/e486871921ccebba0e882bf23bafce0f90fb552e),[886046a](https://github.com/dd/Meringue/commit/886046a56fcfe5e6d5b28a4d7e0973cb01334a6c)]

### Miscellaneous

- 🥚 (core): Im a teapot [[3e46460](https://github.com/dd/Meringue/commit/3e464608e4643ce980b60cb92f46c77c6ea3a58a)]
- 🧪 (conf): Tests for the Settings class [[20741e1](https://github.com/dd/Meringue/commit/20741e179d08d6d1a0cb4e6cbd59bb78cf5387fa),[11352b6](https://github.com/dd/Meringue/commit/11352b65974f42b475d0dfd430495fc49846f100)]
- 🌐 (docs): Translation of documentation into English [[5b00c3a](https://github.com/dd/Meringue/commit/5b00c3ab289df68ce4e3ebccf0fd75186c58fb9a),[a4b5e8e](https://github.com/dd/Meringue/commit/a4b5e8ed2355f576e013e7ca2d43884318badfa9)]
- 📝 (docs): Documentation text update [[5fd1a8c](https://github.com/dd/Meringue/commit/5fd1a8c95b3ba716cb95d80e8a245351739fbd1a),[e59522f](https://github.com/dd/Meringue/commit/e59522f4261015f1b72dc46de77a733e2e2197db),[32dae99](https://github.com/dd/Meringue/commit/32dae9992d27fa15e60126f32117664a596b1717),[ececaf9](https://github.com/dd/Meringue/commit/ececaf9bf4e516af048037f3f2fcf97ed31f32a3),[bd4ec8d](https://github.com/dd/Meringue/commit/bd4ec8d36a5752e866ff0b8dd395e6e092e5058b),[1f1fb0b](https://github.com/dd/Meringue/commit/1f1fb0b6e56d7bf9033cd7e8677c330d07e9f8a8)]


<a name="0.4.0"></a>
## 0.4.0 (2023-04-27)

### Added

-  Added PublishManager.unpublished method [[c64c3bf](https://github.com/dd/Meringue/commit/c64c3bf9b86be0f698db4bc4ab4f3c181f4cc376)]
-  Added PublishQuerySet [[474d232](https://github.com/dd/Meringue/commit/474d2327de37050449041527f8dd76503c8cacae)]
-  Added SortingMixin [[79cea39](https://github.com/dd/Meringue/commit/79cea391cbe680904b84b5a73b84e017dcd8180b)]
-  Added unify_email and unify_phone utilities [[52fca41](https://github.com/dd/Meringue/commit/52fca413464d8d4b14c789a53d08e8eed8cff0b0)]
-  Added template redefining drf base template to remove drf title [[b5bab76](https://github.com/dd/Meringue/commit/b5bab761a90416fa41127aedbe54af2b34edb866)]

### Changed

-  update settings [[5c0fb4d](https://github.com/dd/Meringue/commit/5c0fb4d2348b418aa17af78af7aad14986a80a1c)]
-  update version print function [[a8f6fa5](https://github.com/dd/Meringue/commit/a8f6fa5903f826d1ce595a1615587fcdd454859c)]

### Miscellaneous

-  License type changed [[c48791f](https://github.com/dd/Meringue/commit/c48791f3c4a21e8c25c20f24ec54812ac671ea6c)]
-  refact: Updated package build system [[304daff](https://github.com/dd/Meringue/commit/304daffd13b2da736a93ae567d001a3b30b6441b)]
-  update setup script [[ea51888](https://github.com/dd/Meringue/commit/ea5188871a6057c3de798dcaae6aba72bee1210a)]
-  update files permissions [[0602649](https://github.com/dd/Meringue/commit/06026499c71976b103f5e15326228e1e44eb0dd6)]
-  clear code [[fc56a8b](https://github.com/dd/Meringue/commit/fc56a8b5cca317ccc4f900daa2b845ec66b23683)]
-  update settings [[5c0fb4d](https://github.com/dd/Meringue/commit/5c0fb4d2348b418aa17af78af7aad14986a80a1c)]
-  more structure updates [[91f4de8](https://github.com/dd/Meringue/commit/91f4de8e25a9f6f4cebf9e29e0f83bfae2a42fe9)]
-  some fixes thumbnails [[72f69e0](https://github.com/dd/Meringue/commit/72f69e0b0c2e49cde94f68b28810dc3023df1b55)]
-  add labels for apps [[2657aeb](https://github.com/dd/Meringue/commit/2657aeb57f2cd48142ae08de841a0a1bac5e5c27)]
-  rename PublishModel -> PublishedBase [[5d1bcce](https://github.com/dd/Meringue/commit/5d1bcceae94ef64aa8a973313c17880a26c953d4)]


<a name="0.3.5"></a>
## 0.3.5 (2015-08-25)

### Added

-  Added tag get_with_args_and_kwargs [[4ba35a3](https://github.com/dd/Meringue/commit/4ba35a339efe49f77f3cffc2f1ac6c438259236e)]
-  Added CMTimeMixin [[7181497](https://github.com/dd/Meringue/commit/718149753e3d62613413ba5405717eede676986d)]

### Changed

-  Method for renaming files moved to config [[690daae](https://github.com/dd/Meringue/commit/690daaef16750f1ab98ff383e11ab56463985c30)]

### Miscellaneous

-  verlib added to required dependencies
-  Various fixes [[b149eef](https://github.com/dd/Meringue/commit/b149eefee6716ff75446f602d02cd31721b2d415),[27f6fdd](https://github.com/dd/Meringue/commit/27f6fddf7d42d2ad585aa0ee4cc5b4daefa6d99b),[4efb75c](https://github.com/dd/Meringue/commit/4efb75c793f5a4d7b1c12cb3248cc9604a67207c),[1501eb0](https://github.com/dd/Meringue/commit/1501eb081c39ab05737041f60b00fcc43080a13f),[528812d](https://github.com/dd/Meringue/commit/528812dd4cfd34d939869f0bad6ef8d8ae52be0d),[cbd8d2b](https://github.com/dd/Meringue/commit/cbd8d2b5a254a08e9807de6b243c65babf6ce4b6),[492ec55](https://github.com/dd/Meringue/commit/492ec5598ee70fd657e01cc5316502037f4b143f),[94d2c6c](https://github.com/dd/Meringue/commit/94d2c6c44c0e844ed8c87e1c8f4a794bf2c04018),[ead91c3](https://github.com/dd/Meringue/commit/ead91c3db8ebe6800a1ba81bf225377ea9866f8f)]
-  upload_handlers fix hash [[833a033](https://github.com/dd/Meringue/commit/833a0337a0dd497eceaa82178ee58998368482f4)]
-  Deprecate get_version [[1534329](https://github.com/dd/Meringue/commit/153432904a654e75f14eb0aadadba2831317919e)]
-  Setup reconfigure [[fe928fa](https://github.com/dd/Meringue/commit/fe928fa972ba6dda341aaa0ad1cbdcf9b2836c46)]


<a name="0.3.4"></a>
## 0.3.4 (2015-08-22)

### Added

-  Added documentation with sphinx [[dd0ff73](https://github.com/dd/Meringue/commit/dd0ff736f5641a7a80956f8fa94971941583e0c6)]
-  Added add_placeholder tag to set placeholder field [[9a1847b](https://github.com/dd/Meringue/commit/9a1847b8f95ffa67d3ae1e80dcfd9f9b4a3a7ac9)]

### Miscellaneous

-  Updated dependencies
-  upload_handlers fixed to work with django 1.8 [[0d85888](https://github.com/dd/Meringue/commit/0d85888e3f15c9b76f3595b5946fd8b1fd8c7801)]


<a name="0.3.3"></a>
## 0.3.3 (2015-05-09)

### Miscellaneous

* put_css/put_js:

	- поправлена ссылка на .map
	- добавлен параметр MERINGUE_LOAD_MINI в settings указывающий загружать минифицированный файл или нет (default = DEBUG)


<a name="0.3.2"></a>
## 0.3.2 (2015-05-09)

### Miscellaneous

-  fix PutStatic.\_fix_map_link [[a69232e](https://github.com/dd/Meringue/commit/a69232e8efc33983bef9ec729051b4f93bb721d3)]


<a name="0.3.1"></a>
## 0.3.1 (2015-05-07)

### Added

-  Added get_version method [[a63fc47](https://github.com/dd/Meringue/commit/a63fc4780e5f4fbbf395da5b24b3826da269af0f)]
-  Added unify_email to unify emails
-  Added put_js
-  Added put_css
-  Added put_reset

### Changed

-  Updated build in egg [[4828fa2](https://github.com/dd/Meringue/commit/4828fa241a61ebb58c3de1aa45f2b9400bccf771)]
-  Text printing, replaced by logging [[e1ccffd](https://github.com/dd/Meringue/commit/e1ccffdb8a2dcff88f3c1d6b51928dee9e8740bd)]
-  upload_handlers now uses sha256 instead of md5
-  Updated dependencies

### Miscellaneous

-  Изменена стандартная formset_factory для того что бы выставляла префикс на все формы набора включая управляющие
-  form_fieldsets - при необходимости разбивает форму по группам (fieldset)
-  Шаблонный тег field_render выводит поля форм в заранее заданном виде
-  Шаблонный тег field_render_classes возвращающий список классов для поля
-  Декоратор anonymous_required пропускающий только неавторизованных пользователей


<a name="0.3.0"></a>
## 0.3.0 (2014-07-13)

### Added

-  Added GetAbsoluteUrlMixin
-  Added PreviewImageFileInput

### Changed

-  Renaming files in upload_handlers using file hash sum

### Miscellaneous

-  Library build in egg
-  Refinement of existing opportunities
-  Documentation + tasklist [[fa248d1](https://github.com/dd/Meringue/commit/fa248d13945b81a2e1ddab20d2883d41654c423d),[541ee26](https://github.com/dd/Meringue/commit/541ee26bdc0ca32c848eeb86dec49b38f646c438),[19bf3e9](https://github.com/dd/Meringue/commit/19bf3e92c5fb0428ae9afd3a9ce67c793ddc756a)]
-  LICENSE GNU GPL v3 [[239df42](https://github.com/dd/Meringue/commit/239df42e61c74fae42d412be17adf973370edec0)]
-  Lint [[6b3337f](https://github.com/dd/Meringue/commit/6b3337f96bde71ce38df8ef8d57ffd0391279db6)]
-  Fixed bug with UrlPatterns if name is not urls.py
