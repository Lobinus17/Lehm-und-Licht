# Porträts zu einem Bogen: 5 Spalten, 3 Reihen, je 240 Punkte
import os
from PIL import Image
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';L=['alma','jorin','hedda','till','ida','bruno','selma','nino','nela','oskar','runhild','nadim','mei','bertram'];Q=240
c=Image.new('RGBA',(5*Q,3*Q))
for i,n in enumerate(L):c.paste(Image.open(S+f'render/out/leute/{n}.png').convert('RGBA').crop((36,18,284,266)).resize((Q,Q),Image.LANCZOS),(i%5*Q,i//5*Q))
c.save(S+'leute.webp',quality=86,method=6);print(os.path.getsize(S+'leute.webp')//1024,'KB')
