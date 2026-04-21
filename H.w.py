class USA:
    def __init__(self):
        self.name= "USA"    
    def language(self): 
        return "English"
    def Capital (self):
        return  "Washington_DC"



class India:    
    def __init__(self):
        self.name= "India"
    def language(self): 
        return  "Hindi"   
    def Capital (self):
        return  "New Delhi" 

usa=USA()
india=India()

for obj in (usa,india):
    print(f"country: {obj.name}") 
    print(f"language: {obj.language()}")
    print(f"capital: {obj.Capital()}") 
    
