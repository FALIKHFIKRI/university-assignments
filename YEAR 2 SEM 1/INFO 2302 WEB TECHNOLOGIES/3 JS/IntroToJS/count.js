var number1 = 10;
var number2 = 20;
var myNumber1 = '3';
var myNumber2 = '4';

var num = 47;
var address = 'Jalan Gombak'; 

var num3 = 50;
var num4 = 100;

var count1 = number1 + number2;
var count2 = myNumber1 + myNumber2;

/*
var el = document.getElementsByClassName("result");
el[0].textContent = count1;
el[1].textContent = count2;
el[2].textContent = num;
el[3].textContent = address;
*/
/*
var el = document.getElementById('one');
el.textContent = count1; 

var el = document.getElementById('two');
el.textContent = count2; 

var el = document.getElementById('three');
el.textContent = num; 

var el = document.getElementById('four');
el.textContent = address; 
*/
var el = document.getElementById('add');
el.textContent = num + ' ' + address; 

var multiply = num3 * num4; 
var el = document.getElementById('multiply');
el.textContent = multiply; 


var el = document.querySelector('#one');
el.textContent = count1;

var el = document.querySelector('#two');
el.textContent = count2;

var el = document.querySelectorAll('.result');
el[2].textContent = num;

var el = document.querySelectorAll('span');
el[3].textContent = address;

/* 
A summary of Document Object Model(DOM) methods:
//retrieve a single node
var el = document.getElementById('one'); 
var el = document.querySelector("#one");
var el = document.querySelector("select");


//retrieve a nodelist 
var el = document.getElementsByClassName("result");
var el = document.getElementsByTagName("span");
var el = document.querySelectorAll("span");
*/
