import sys
sys.path.insert(0,r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist")
from h06 import write
AR=["Both the statements are individually true and Statement II is the correct explanation of Statement I","Both the statements are individually true but Statement II is not the correct explanation of Statement I","Statement I is true but Statement II is false","Statement I is false but Statement II is true"]
FAST="Mahatma Gandhi undertook 'fast unto death' against the Communal Award. He, however, discontinued the fast, because"
FO=["the Congress leaders successfully prevailed upon Mahatma Gandhi to accept the Award","the British Government withdrew the Communal Award","of the conclusion of the Poona Pact","the weaker classes openly opposed the Award"]
R=[
("CDS (II) 2009","Which among the following was not one of the provisions of the 'Communal Award' ?",["Members of the depressed classes were assigned reserved seats and separate electorates","Separate electorates for the Muslims","Separate electorates for the Europeans and the Sikhs","The separate electorates were to lapse at the end of 10 years"],"d"),
("CSE 2013","The people of India agitated against the arrival of Simon Commission because",["Indians never wanted the review of the working of the Act of 1919","Simon Commission recommended the abolition of Dyarchy (Diarchy) in the Provinces","there was no Indian member in the Simon Commission","the Simon Commission suggested the partition of the country"],"c"),
("NDA (II) 2009","Assertion (A) : There was a country-wide agitation against the Simon Commission.\nReason (R) : The members of the Simon Commission discontinued their work in face of the country-wide agitation.",["Both A and R are individually true and R is the correct explanation of A","Both A and R are individually true but R is not the correct explanation of A","A is true but R is false","A is false but R is true"],"c"),
("CDS (I) 2017","Statement I : The Poona Pact provided for 151 reserved seats for the scheduled castes to be elected by a joint, not separate, electorate.\nStatement II : Dr. B. R. Ambedkar withdrew from active politics for almost a decade when the Communal Award was revoked.",AR,"c"),
("CAPF 2018","Statement I : Mahatma Gandhi went on a fast unto death against the Communal Award announced by the British Government.\nStatement II : The Poona Pact resulted in a joint electorate with an enhanced number of seats reserved for Depressed Classes.",AR,"a"),
("NDA (II) 2009",FAST,FO,"c"),
("NDA (II) 2009",FAST,FO,"c"),
("CISF (AC) 2010-11","Consider the following statements regarding the Simon Commission :\n1. The Simon Commission did not include a single Indian member though its purpose was to prepare a future constitution for India\n2. The members of the Commission discontinued their work in the face of the countrywide agitation\nWhich of the above statements is/are correct ?",["1 only","2 only","Both 1 and 2","Neither 1 nor 2"],"a"),
("CDS (II) 2011","The first effort at drafting a Dominion Status Constitution for India was made in response to the",["Minto-Morley Reforms","Montague-Chelmsford Reforms","Simon Commission","First Round Table Conference"],"c"),
]
write(106,R)
