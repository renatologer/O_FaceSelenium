import pyautogui
import pandas as pd
import pyodbc as pyodbc
import pyautogui
from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import traceback
import os
import time

import getpass
driver = webdriver.Chrome()

driver.get("https://www.facebook.com/")
time.sleep(4)
#driver.find_element(By.ID, "email").send_keys("As")
#time.sleep(4)

#driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[1]/div[2]/div/input").send_keys("As")





# for driver in pyodbc.drivers():



#   print(driver)
#  x= 'Je'

#  database = '[AdventureWorks2017]'

#  username = 'Je\Teste'

#  password ='Casa'
#  cnxn = pyodbc.connect(r'DRIVER={ODBC Driver 18 for SQL Server};SERVER='+x+';DATABASE='+database+';UID='+username+';PWD='+password+';Encrypt=no')
#driver = webdriver.Chrome()

#driver.get("https://www.facebook.com/")
time.sleep(4)
conn = pyodbc.connect('DRIVER={SQL Server};'
           'SERVER=JE;'
           'DATABASE=AdventureWorks2017;'
           'Trusted_connection = yes;')

conectar=pyodbc.connect
cursor=conn.cursor()
cursor.execute ("SELECT REPLICATE ('0',11-LEN ([CPF])) + [CPF] as [CPF],[OBSER],[CADASTRO],[cdca],[cdproce],[Tipo] FROM [AdventureWorks2017].[Person].[PROCESSA] where cdproce is NULL and REPLICATE ('0',11-LEN ([CPF])) + [CPF] is NOT NULL")


i=1;
c=1;
#for b in range (0,10):

for i in range (0,10):








  for row in cursor:

#time.sleep(4)
    driver.find_element(By.ID, "email").send_keys(row[0])

    time.sleep(4)
# time.sleep(4)
#time.sleep(4)
#driver.find_element(By.ID, "email").send_keys(row[1])
    time.sleep(4)
    driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[1]/div[2]/div/input").send_keys(row[1])
    time.sleep(4)

    driver.find_element(By.ID, "email").clear()
    driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[1]/div[2]/div/input").clear()




#driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[2]/button").click()
  i = 1 + i;

  print(i);

#driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[1]/div[2]/div/input").send_keys(row[1])

 #cursor.execute("update REPLICATE ('0',11-LEN ([CPF])) + [CPF] as [CPF],[OBSER],[CADASTRO],[cdca],[cdproce],[Tipo] FROM [AdventureWorks2017].[Person].[guarda] where cdproce is NULL and REPLICATE ('0',11-LEN ([CPF])) + [CPF] is NOT NULL")

 #conn.commit()
# rows=cursor.execute('SELECT *  FROM [AdventureWorks2017].[dbo].[AI]')

#for row in cursor



#  print(cursor)

#for row in list(rows)

#for row in cursor:



# cursor.execute("insert into [AdventureWorks2017].[dbo].[ASI] values ('"+str[Nome]+"',getdate(),'"+str[senha]+"')")
#cursor.execute('insert into [AdventureWorks2017].[dbo].[ASI] values ('+ str(row[0]))
b=cursor.execute("SELECT TOP (1000) [ccTexto] ,[ccProcessamento],[senha]  FROM [AdventureWorks2017].[dbo].[Ai]")


#conn.commit()
#c= 1 + i;
#print("O C",c)

for b in cursor:

    print("O b",b)
#pyautogui.write(str(Nome))
