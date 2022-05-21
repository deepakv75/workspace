 pipeline =[ { 
    '$group' : {
                _id: {
                    'device_id' : '$device_id', 
                    'day' : {
                    '$dateToString' : {
                        'format': '%d/%m/%Y',
                        'date': '$timestamp'
                        }
                    }
                },
                'min': {'$min': '$value'},
                'max': {'$max': '$value'},
                'avg': {'$avg': '$value'},
        
                },
    
  },
  {
    '$project': {
                    'device_id' : '$_id.device_id',
                    'date' : '$_id.day',
                    'min_value' : '$min',
                    'max_value' : '$max',
                    'avg_value' : '$avg'
                }
  },
  {
    '$sort' :   {
                    device_id: 1,
                    date : 1
                }
  }
 ]