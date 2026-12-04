$env:PYTHONIOENCODING='utf-8'
cd E:\History_Kannada_Book\work
foreach($i in 1..15){$c='C{0:D2}' -f $i; "K $c"; python build3cc.py $c 2>&1 | Select-Object -Last 2}
python finish_cc.py book Computer_Whole_Book_Colour_Kannada.pdf 2>&1 | Select-Object -Last 5
foreach($i in 1..15){$c='C{0:D2}' -f $i; "E $c"; python build3ce.py $c 2>&1 | Select-Object -Last 2}
python finish_ce.py book Computer_Whole_Book_Colour_English.pdf 2>&1 | Select-Object -Last 5
"ALLDONE"
