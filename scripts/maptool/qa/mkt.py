import sys
css=sys.argv[1]
page="<html><head><style>"+css+"</style></head><body><div id='v'></div></body></html>"
parts=[]
for ch in page:
    pass
s=page.replace('"',"'")
s='"'+s.replace('{','" + L + "').replace('}','" + R + "')+'"'
print('[h: closeOverlay("QATEST")][h: closeOverlay("S7 Heartbeat")][h: L=decode("%7B")][h: R=decode("%7D")][h: p = '+s+'][overlay("QATEST", "zorder=9"): {[r: p]}]')
