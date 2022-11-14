import pandas as pd
import math
 
# read DataFrame
data = pd.read_csv("iot-raw-data.csv")
csv_rows=len(data.axes[0])
# no of csv files with row size
size = 5000
k = math.ceil(csv_rows /size)

print ('k'+str(k))
print('csv_ros'+str(csv_rows))

for i in range(k):
    start_row = size*i
    end_row = size*(i+1)
    
    if(end_row > csv_rows):
        end_row=csv_rows
    print('start_row'+str(start_row))
    print('end_row'+str(end_row))

    df = data[start_row:end_row]
    df.to_csv(f'iot-raw-data-{i+1}.csv', index=False)
 