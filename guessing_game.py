#khman
secert='Eman'
guss=''
guss_count=0
guss_limiut=3
out_of_guss=False

while guss!=secert and not out_of_guss:
    if guss_count<guss_limiut:
        guss=input('enter secret:')
        guss_count+=1
    else:
        out_of_guss=True
        
if out_of_guss:
        print('you loser')
else:
        print('you win')