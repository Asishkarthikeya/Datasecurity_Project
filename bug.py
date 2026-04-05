# Source - https://stackoverflow.com/a/3445565
# Posted by Wolph
# Retrieved 2026-04-05, License - CC BY-SA 2.5

methods = []                       
for i in range(10):                        
    methods.append(lambda x: x + i)        

print methods[0](10)                       
