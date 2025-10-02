var fs = require('fs');
var input = [];

fs.promises.readFile('./codes/Battle/MDF_Mai_2014/Compression/input3.txt', 'utf8')
.then( (data) => {input.push(data)})
.then(() => {
    // output = []
    input.forEach((line) => {
        // console.log(line)
        let a = line.split("")
        // console.log(a)
        let b = []
        let n = 1
        let prev = a[0]
        a.forEach((val, i) => {
            if (i>0){
                prev = a[i-1]
                // console.log("---", i, n, a.length-1)
                if ((val == prev) & (i != (a.length-1))) {
                    n += 1
                } else {
                    if ((val == prev) & (i == (a.length-1))) {
                        n += 1
                    }
                    // console.log("n = ", n)
                    if (n==1) {
                        // console.log(i,n)
                        b.push(prev);
                    } else if (n==2) {
                        // console.log(i,n)
                        b.push(prev);
                        b.push(prev);
                    } else {
                        // console.log(i,n)
                        b.push(n.toString())
                        b.push(prev)
                    }
                    n = 1
                    if ((val != prev) & (i == (a.length-1))) {
                        b.push(val)
                    }
                }
            }
        })
        // console.log("smt")
        // console.log(b)
        console.log(b.join(''))
        // output.push(b.join(''))
    })
    // return output.join('')
})
.then(()=> {
    console.log("output: ")
    fs.readFile('./codes/Battle/MDF_Mai_2014/Compression/output3.txt', 'utf8', (err, data) => {
        console.log(data)
    })
})

