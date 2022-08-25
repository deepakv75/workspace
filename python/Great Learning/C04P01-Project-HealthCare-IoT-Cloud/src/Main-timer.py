from AlertDataModel import AlertDataModel
from RawDataModel import RawDataModel
from AggregateModel import AggregateModel
import time


ad = AggregateModel()

start_time = time.time()
ad.aggregate_device_data('BSM_G101' , '2022-08-24 22:00:00', '2022-08-24 23:00:00')
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
start_time = time.time()
ad.aggregate_device_data('BSM_G102' , '2022-08-24 22:00:00', '2022-08-24 23:00:00')
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))

da = AlertDataModel()

start_time = time.time()
da.device_alert('BSM_G101', '2022-08-24 22:00:00', '2022-08-24 23:00:00')
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
start_time = time.time()
da.device_alert('BSM_G102', '2022-08-24 22:00:00', '2022-08-24 23:00:00')
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))