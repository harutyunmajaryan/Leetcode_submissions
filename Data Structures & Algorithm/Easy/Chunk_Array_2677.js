/**
 * @param {Array} arr
 * @param {number} size
 * @return {Array}
 */
var chunk = function(arr, size) {

    if (arr.length == 0){
        return []
    }
    
    const array = [];
    let subArray = [];
    let counter = 0;
    for(let i = 0; i < arr.length; i++){
        subArray.push(arr[i]);
        counter = counter + 1;
        if (counter == size){
            array.push(subArray);
            subArray = [];
            counter = 0;
        }
    }
    if (counter > 0){
        array.push(subArray);
    }

    return array;
};
