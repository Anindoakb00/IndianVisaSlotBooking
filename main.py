import random
import sqlite3
import time

from Bots.AllPageBot import AllPageBot
from Pages.MessagePage import MessagePage
from Pages.ProfilePage import ProfilePage

all_page = AllPageBot()

web_site_link = "https://appointment.ivacbd.com/"

all_page.driver.get(web_site_link)

print(input(":"))
