# Imports AlertDataModel and AggregateModel for operations
from AlertDataModel import AlertDataModel
from AggregateModel import AggregateModel

# Aggregating Data for each device for a time range
ad = AggregateModel()
ad.aggregate_device_data('iot-thing-1' , '2022-08-24 22:00:00', '2022-08-24 23:00:00')
ad.aggregate_device_data('iot-thing-2' , '2022-08-24 22:00:00', '2022-08-24 23:00:00')

# Alerting the found anomalies defined in "rules.json" 
da = AlertDataModel()
da.device_alert('iot-thing-1', '2022-08-24 22:00:00', '2022-08-24 23:00:00')
da.device_alert('iot-thing-2', '2022-08-24 22:00:00', '2022-08-24 23:00:00')
