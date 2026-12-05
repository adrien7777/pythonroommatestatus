#Three Plain English Tests:

#1. When a user submits a status, location, and reason, the server should respond
#with a success code, and the status, location, and reason, should physically appear on the browser

#2. When a user doesn't input one/all of the required fields, the server responds with an error code (400)
#If the fields are partially inputted, they will not be saved nor will they appear  on the browser

#3. When a user inputs too long of a field, the server should respond with error code 400,
#and it should not save any results or appear in the browser