"""Constants for the Hangzhou Ranqi integration."""

from datetime import timedelta

DOMAIN = "hangzhou_ranqi"

CONF_USER_NUMBER = "user_number"
CONF_ADDRESS = "address"
CONF_LOGGED_IN_USER = "logged_in_user"

COOKIE_LOGGED_IN_USER = "logged_in_user"

DEFAULT_SCAN_INTERVAL = timedelta(hours=2)

API_BASE_URL = "https://ht-service.hzgas.cn"
USER_BASE_INFO_PATH = "/card_no/OnlineService/transferSystem/userBaseInfo"
QUERY_METER_DATE_PATH = "/card_no/OnlineService/transferSystem/queryMeterDate"

ATTR_ADDRESS = "address"
ATTR_METER_NO = "meter_no"
ATTR_READING = "reading"
ATTR_USE_TIME = "use_time"
ATTR_USER_NUMBER = "user_number"
