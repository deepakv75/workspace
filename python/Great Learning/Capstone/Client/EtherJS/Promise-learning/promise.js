const util = require("util")

// First Way
/*
function perfectSquare (number) {
    return new Promise(function (fulfilled, rejected) {
      const bool = Number.isInteger(Math.sqrt(number))
      if (!bool) {
          return rejected( new Error(`Number ${number} is NOT a perfect square`) )
      }
      fulfilled( `Number ${number} is a perfect square` )
    })
  }
  perfectSquare(5).then(res => {
    console.log(res)
  })
  .catch(err => {
    console.log(err.message)
  })
  */

/* Second Way
function perfectSquare (number, callback) {
  const bool = Number.isInteger(Math.sqrt(number))
  if (bool) {
    return callback(`Number ${number} is NOT a perfect square` )
  }
  callback(`Number ${number} is a perfect square`)
}

perfectSquare[util.promisify.custom] = (number) => {
  return new Promise((resolve, reject) => {
      perfectSquare(number,(value) => {
          if (value.includes('NOT')) {
              reject(value);
          } else {
              resolve(value);
          }
      });
  });
};
 
*/

// Third way node asyc (err, res) model
function perfectSquare(number, callback) {
    const bool = Number.isInteger(Math.sqrt(number))
    if (bool) {
        return callback(`Number ${number} is NOT a perfect square`)
    }
    callback(null, `Number ${number} is a perfect square`)
}


//perfectSquare(25, callback)


let promiseCall = util.promisify(perfectSquare)
promiseCall(25).then(res => {
    console.log(res)
}).catch(err => {
        console.log('err' + err)
})
