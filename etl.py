import requests,pymongo,mysql.connector,csv,json
from pymongo import MongoClient
#extract
resp_data=requests.get("https://dummyjson.com/carts")
cart_data=resp_data.json()['carts']
print(cart_data)

#transform
json_data=[]
csv_data=[]
for cart in cart_data:
    for product in cart['products']:
        json_data.append({
                        "id":cart['id'],
                        "product_id":cart['products'],
                        "total":cart['total'],
                        "dicountedTotal":cart['discountedTotal'],
                        "totalProducts":cart['totalProducts'],
                        "totalQuantity":cart['totalQuantity']
    })
for cart in cart_data:
    csv_data.append((
                    cart['id'],
                    json.dumps(cart["products"]), 
                    cart['total'],
                    cart['discountedTotal'],
                    cart['totalProducts'],
                    cart['totalQuantity']
    ))
#load into json file:
fp=open('carts_data.json','w')
data=json.dump(json_data,fp)
print("new json file created")
#load into csv file:
fp1=open('carts_data.csv','w',newline="")
obj=csv.writer(fp1)
obj.writerow(['id','products','total','dicsountedTotal','totalProducts','totalQuantity'])
obj.writerows(csv_data)
print('new csv file created')
try:
#load into mysql
    dbcon=mysql.connector.connect(host='localhost',username='root',password='root',database='gnana')
    print(dbcon.is_connected())
    cursor=dbcon.cursor()
   
    sql_st='''insert into carts values(%s,%s,%s,%s,%s,%s)'''
    cursor.executemany(sql_st,csv_data)
    dbcon.commit()
    print('loaded into sql database')
except mysql.connector.Error as err:
    print(err)

#load into mongodb
    # try:
    #     client=pymongo.MongoClient('mongodb://localhost:27017/')
    #     db=client['etl_demo']
    #     cart_data=db['carts']
    #     cart_data.insert_Many(json_data)


