from fastapi_babel import BabelConfigs

babel_config: BabelConfigs = BabelConfigs(
    ROOT_DIR='/src',
    BABEL_DEFAULT_LOCALE='en',
    BABEL_TRANSLATION_DIRECTORY='/app/app_api/i18n',
)
