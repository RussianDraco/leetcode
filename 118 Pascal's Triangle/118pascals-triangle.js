/**
* @param {number} numRows
* @return {number[][]}
*/

function nextRow(row) {
    let out = [1];

    for (let i = 0; i < row.length - 1; i++) {
        out.push(row[i] + row[i + 1])
    }

    out.push(1)

    return out
}

var generate = function(numRows) {
    let out = [[1]]; if (numRows == 1) {return out;}
    out.push([1, 1]); if (numRows == 2) {return out;}
    out.push([1, 2, 1]); if (numRows == 3) {return out;}

    for (let i = 2; i < numRows - 1; i++) {
        out.push(nextRow(out[i]))
    }

    return out;
};