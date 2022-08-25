import csv
import json

csvfile = open('BSM_RAW_DATA_25.csv', 'r')
jsonfile = open('BSM_RAW_DATA.json', 'w')

fieldnames = ("deviceid","timestamp","sensor_type","value")
reader = csv.DictReader( csvfile, fieldnames)
for row in reader:
    json.dump(row,jsonfile)
    jsonfile.write('\n')