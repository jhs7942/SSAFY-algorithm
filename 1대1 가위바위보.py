A,B = input().split( )

Answer = ""



if int(A) < int(B):
    Answer = "B"
else: Answer = "A"

if(int(A) == 3 and int(B) == 1):
    Answer = "B"
elif (int(A) == 1 and int(B) == 3):
    Answer = "A"


print(Answer)