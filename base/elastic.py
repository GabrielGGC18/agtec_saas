from decouple import config

APP_ID = "agtec_saas"

ELASTIC_APM = {
    "SERVICE_NAME": "agtec_saas",
    "SERVER_URL": config("ELASTIC_APM_SERVER_URL"),
    "DEBUG": config("DEBUG", default=False, cast=bool),
    "ENVIRONMENT": config("ENVIRONMENT", default="desenvolvimento"),
}