var i=0;
var x=0;
var myArray = [];
for (i=0; i < msg.payload.ScannedCount; i++){
    myArray[x] = {
        'deviceid' : (msg.payload.Items[i].deviceid.S),
        'value' : (msg.payload.Items[i].value.N)
    }
    x = x+1
}
msg.payload = myArray;
return msg;