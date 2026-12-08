/* Add lesson objects here; no changes to the application engine are required for supported activity types. */
window.VILLAGE_DAYS=[{id:'sample-01',title:'First day',lessons:[
{id:'math-add-5',subject:'Orchard',skill:'Combine groups to 5 and 7',icon:'apple',scene:'orchard-landscape.webp',steps:[
{kind:'number',a:2,answer:2,choices:[1,2,3],prompt:'Look in our basket. There are two apples. Touch the number that tells how many apples we have.',audio:'bella-basket-two.mp3'},
{kind:'pick',a:2,b:3,prompt:'Wonderful. Now pick three more apples from the tree. Touch each apple to put it in our basket.',audio:'bella-pick-three.mp3'},
{kind:'number',a:2,b:3,answer:5,choices:[4,5,6],prompt:'Now count every apple in our basket. How many apples do we have altogether? Touch the number.',audio:'bella-total-five.mp3'},
{kind:'explain',a:2,b:3,focus:'+',prompt:'This little cross is the plus sign. It tells us to put our two groups together.',audio:'bella-plus.mp3'},
{kind:'explain',a:2,b:3,focus:'=',prompt:'Two plus three is five. The equals sign means the amount on each side is the same. We have five apples in all.'},
{kind:'pick',a:4,b:3,prompt:'Let’s try another. There are four apples in the basket. Add three more. Touch the three apples on the tree.',audio:'bella-pick-four-three.mp3'},
{kind:'number',a:4,b:3,answer:7,choices:[6,8,7],prompt:'Four plus three. Count all the apples. How many are there altogether? Touch the number.',audio:'bella-total-seven.mp3'},
{kind:'explain',a:4,b:3,prompt:'Four plus three is seven. Lovely work!'}]},
{id:'phonics-m',subject:'Little Library',skill:'Hear initial /m/ in spoken words',icon:'book',scene:'schoolroom.webp',steps:[
{kind:'sound',prompt:'Listen to these words: moon, mouse, milk. They all begin with the same sound. Look at the letter that stands for that sound.',letter:'m'},
{kind:'choice',prompt:'Which word starts with the same sound as moon? Tap a picture. You can listen to each word first.',choices:[{label:'sun',symbol:'☀️'},{label:'mouse',symbol:'🐭'},{label:'fish',symbol:'🐟'}],answer:'mouse'},
{kind:'choice',prompt:'Which word starts with the same sound as mouse?',choices:[{label:'milk',symbol:'🥛'},{label:'leaf',symbol:'🍃'},{label:'dog',symbol:'🐕'}],answer:'milk'},
{kind:'choice',prompt:'The letter M stands for the first sound in moon. Find the lowercase letter m.',choices:[{label:'s',symbol:'s'},{label:'m',symbol:'m'},{label:'t',symbol:'t'}],answer:'m'}]},
{id:'handwriting-m',subject:'Schoolroom',skill:'Practice letter M on paper with an adult',icon:'pencil',scene:'schoolroom.webp',steps:[{kind:'paper',letter:'M m',prompt:'It is time to practice on paper. Ask a grown-up to help you find the letter M handwriting page. Follow the model slowly, then try a few letters on your own.',link:'https://www.k12reader.com/handwriting-practice-worksheets-block-style-print/'}]},
{id:'nature-stream',subject:'Woodland',skill:'Recognize living and nonliving things',icon:'leaf',scene:'garden-stream.webp',steps:[{kind:'explain',prompt:'Living things need resources to grow and stay alive. A tree is living. A stone is not living.'},{kind:'choice',prompt:'Which of these is a living thing?',choices:[{label:'stone',symbol:'🪨'},{label:'tree',symbol:'🌳'},{label:'chair',symbol:'🪑'}],answer:'tree'},{kind:'choice',prompt:'Which of these is not a living thing?',choices:[{label:'bird',symbol:'🐦'},{label:'flower',symbol:'🌷'},{label:'stone',symbol:'🪨'}],answer:'stone'}]}]}];
