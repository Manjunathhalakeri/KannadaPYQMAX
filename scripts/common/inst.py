from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
for w,name in ((500,"Medium"),(700,"Bold")):
    f=TTFont("fonts/BalooTamma2.ttf")
    inst=instancer.instantiateVariableFont(f,{"wght":w})
    inst.save(f"fonts/BalooTamma2-{name}.ttf"); print(name)
