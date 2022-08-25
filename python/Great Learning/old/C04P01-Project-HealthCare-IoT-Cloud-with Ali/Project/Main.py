from RawDataModel import RawDataModel

rdm = RawDataModel()

print(len(rdm.find_all()))

print(rdm.find('BSM_G101', 'SPO2', '2022-08-22 23:07:00', '2022-08-22 23:08:00'))