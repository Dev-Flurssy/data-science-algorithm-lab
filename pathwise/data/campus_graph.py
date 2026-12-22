graph ={
    
    'University Main Gate': {
    'Law Faculty': 100,
    'University Library': 300
},

'Law Faculty': {
    'University Main Gate': 100,
    'Administration Building': 250,
    'University Library': 300
},

'University Library': {
    'University Main Gate': 300,
    'Law Faculty': 300,
    'Engineering Building': 400,
    'Sports Complex': 800
},

'Administration Building': {
    'Law Faculty': 250,
    'Shopping Mall': 450,
    'Mosque': 500
},

'Shopping Mall': {
    'Administration Building': 450,
    'Mosque': 200
},

'Mosque': {
    'Administration Building': 500,
    'Shopping Mall': 200
},

'Engineering Building': {
    'University Library': 400,
    'Main Bus Stop': 600,
    'Accommodation Area': 700
},

'Sports Complex': {
    'University Library': 800,
    'Accommodation Area': 300,
    'Main Bus Stop': 300
},

'Main Bus Stop': {
    'Sports Complex': 300,
    'Accommodation Area': 200,
    'Engineering Building': 600
},

'Accommodation Area': {
    'Sports Complex': 300,
    'Main Bus Stop': 200,
    'Engineering Building': 700
}
       }