import boto3
import boto3.session
import threading
import csv
import pandas as pd
import math
import json
from decimal import Decimal
import sys
import time
import threading
import os

boto3.setup_default_session(profile_name='carzso')
autoscaling_client = boto3.client('application-autoscaling')
#Read capacity
autoscaling_client.register_scalable_target(ServiceNamespace='dynamodb',
                                            ResourceId='table/iot-raw-data',
                                            ScalableDimension='dynamodb:table:ReadCapacityUnits',
                                            MinCapacity=1,
                                            MaxCapacity=10)
#Write capacity
autoscaling_client.register_scalable_target(ServiceNamespace='dynamodb',
                                            ResourceId='table/iot-raw-data',
                                            ScalableDimension='dynamodb:table:WriteCapacityUnits',
                                            MinCapacity=100,
                                            MaxCapacity=1000)


# Class for creating upload threads for concurrent data upload
class DynamoDBUploadThread(threading.Thread):

    total_rows = 0

    def __init__(self, filename, tablename):
        super().__init__()
        self.filename = filename
        self.tablename = tablename
        self.total_rows = 0
        self.row_counts = 0

    # Creating a seperate boto3 session for each thread and then uploading
    # the files
    def run(self):
        
        boto3.setup_default_session(profile_name='carzso')
        dynamodb = boto3.resource('dynamodb')
        
        tableName = self.tablename
        
        # open cs files and read the data
        csvfile = open(self.filename)
        rows = csv.DictReader(csvfile)
        table = dynamodb.Table(tableName)
        #print(f"Start uploading - {self.filename}")
        rows = list(rows)
        self.total_rows = len(rows)  

        # create a batch writer which will automatically take care of
        # 25 rec/sec batch
        with table.batch_writer() as batch:
            i=0
            for row in rows:
                i+=1
                self.row_counts = i
                #Deliberately given sleep for 1 sec or better write through put
                if(i % 25 == 0):
                    time.sleep(1)
                data={
                        'deviceid': row['deviceid'],
                        'timestamp': row['timestamp'],
                        'datatype': row['datatype'],
                        'value': float(row['value'])
                    }
                batch.put_item(Item=json.loads(json.dumps(data),parse_float=Decimal))
    
    # Returing the total records processed and total records to be handled
    # by this thread
    def get_progress(self):
        """Can be called at any time before, during or after thread
        execution, to get current progress."""
        return self.total_rows, self.row_counts

# Class for spliting the csv files to smaller chuncks using pandas
class CSVSplit():
    def __init__(self, filename, row_count=1000):
        self.filename = filename
        self.row_count = row_count

    # Spliting file in to smaller files to be handed over the the thread
    # it wil divide the no of files (k) on the basis of total no of records
    # divide by the chunksize
    def do(self):
        splitted_files = []
        # read DataFrame
        data = pd.read_csv(f'{self.filename}.csv')
        csv_rows=len(data.axes[0])
        # no of csv files with row size
        size = self.row_count
        k = math.ceil(csv_rows/size)
        for i in range(k):
            start_row = size*i
            end_row = size*(i+1)
            
            if(end_row > csv_rows):
                end_row=csv_rows
            df = data[start_row:end_row]

            split_filename = f'{self.filename}-{i+1}.csv'
            df.to_csv(split_filename, index=False)
            splitted_files.append(split_filename)
        return splitted_files, csv_rows

# For priting progress bar 
def print_progress_bar(index, total, label,start_time, end_time):
    n_bar = 50  # Progress bar width
    progress = index / total
    min, sec = divmod((end_time-start_time), 60)
    time_taken = '%02d:%02d' % (min, sec)
    #print(f"[{'=' * int(n_bar * progress):{n_bar}s}] {int(100 * progress)}% {index}/{total} {label}", end="\r", flush=False)
    sys.stdout.write('\r\r')
    sys.stdout.write(f"[{'=' * int(n_bar * progress):{n_bar}s}] {int(100 * progress)}% {index}/{total} {time_taken}m {label}")
    sys.stdout.flush()

start_time = time.time()

# STEP 1. Spliting the mail file in to 5000 small chunks 
# it will create smaller csv files

filename = os.path.dirname(os.path.abspath(__file__))+'/'+'iot-raw-data'

csv_split = CSVSplit(filename,2000)
(splitted_files, total_rows) = csv_split.do()

# STEP 2 -  Created no of threads to handle the uploading of the data on the 
# basis of no of csv files..it will start the threads also
threads = []
for file in splitted_files:
    th = DynamoDBUploadThread(file,'iot-raw-data')
    threads.append(th)
    th.start()

# STEP3 - getting the progress of all the threads by calling their
# get_progress() methods, which return how many records processed.
# Then total all the record process till now by each thread and 
# generate the progress bar
while True:
    time.sleep(0.25)
    total_row_processed = 0
    for th in threads:
        (th_total_rows, row_counts) = th.get_progress()
        total_row_processed += row_counts
        end_time=time.time()
    print_progress_bar(total_row_processed, total_rows, "uploading", start_time, end_time)
    if(total_row_processed >= total_rows):
        break

# STEP 4. Waiting all the threads to be completed
for th in threads:
    th.join()

end_time=time.time()

# STEP 5. Last complete message
print_progress_bar(total_row_processed, total_rows, "completed", start_time, end_time)

#Read capacity
autoscaling_client.register_scalable_target(ServiceNamespace='dynamodb',
                                            ResourceId='table/iot-raw-data',
                                            ScalableDimension='dynamodb:table:ReadCapacityUnits',
                                            MinCapacity=5,
                                            MaxCapacity=10)
#Write capacity
autoscaling_client.register_scalable_target(ServiceNamespace='dynamodb',
                                            ResourceId='table/iot-raw-data',
                                            ScalableDimension='dynamodb:table:WriteCapacityUnits',
                                            MinCapacity=5,
                                            MaxCapacity=10)