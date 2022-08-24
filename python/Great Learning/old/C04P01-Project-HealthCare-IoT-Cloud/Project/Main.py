from AlertDataModel import AlertDataModel
from RawDataModel import RawDataModel
from AggregateModel import AggregateModel

#ad = AggregateModel()

#ad.aggregate_device_data('BSM_G101' , '2022-08-24 10:00:00', '2022-08-24 11:00:00')
#ad.aggregate_device_data('BSM_G102' , '2022-08-24 10:00:00', '2022-08-24 11:00:00')

da = AlertDataModel()

da.device_alert('BSM_G101', '2022-08-24 10:00:00', '2022-08-24 11:00:00')
da.device_alert('BSM_G102', '2022-08-24 10:00:00', '2022-08-24 11:00:00')
