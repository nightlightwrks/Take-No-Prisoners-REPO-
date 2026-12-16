init python:
    
    def clamp(num, mini, maxi):
        if num < mini:
            num = mini
        elif num > maxi:
            num = maxi 
    
    class Twod6:
        def __call__(self):
            a = renpy.random.randint(1, 6)
            b = renpy.random.randint(1, 6)
            
            return a, b
    
    def success_rate(mood, dice):
        if sum(dice) - mood <=0:
            print(dice)
            return True
        else:
            print(dice)
            return False 
        
    
    

            
    class Aero:
        def __init__(self, chara, stats, mood):
            self.c = chara
            self.stats = stats
            self.mood = mood 
        
        def statMath(self, stat, value):
            if isinstance(stat, tuple):
                if isinstance(value, tuple):
                    for word, num in zip(stat, value):
                        self.stats[word] += num 
                else:
                    for word in stat:
                        self.stats[word] += value 
                        
            else:
                
                self.stats[stat] += value
            
            if isinstance(stat, tuple):
                for i in stat:
                    self.stats[i] = 0 if self.stats[i] < 0 else 100 if self.stats[i] > 100 else self.stats[i]
            
            else:
                        
                self.stats[stat] = 0 if self.stats[stat] < 0 else 100 if self.stats[stat] > 100 else self.stats[stat]
                
            
        
        def moodMath(self, value):
            self.mood += value 
            
            self.mood = 0 if self.mood < 0 else 12 if self.mood >12 else self.mood
            
        
        @property 
        def g_mood(self):
            return self.mood 
        
        
        
        def stat_num(self, name):
            return self.stats[name]
            
    
    class Jobsystem:
        def __init__(self, name, niceName, desc, statpay):
            self.name = name
            self.niceName = niceName
            self.desc = desc
            self.statpay = statpay 
            
        
        def statGains(self, success):
            if success:
                riot = self.statpay
                riot.popitem()
            for k, v in riot.items():
                aero.statMath(k, v)
            else:
                for k, v in self.statpay.items():
                    aero.statMath(k,v)
                
        
        
    def log_label(name, abnormal):
        '''
        Logs labels we have been to.
        '''
        try:
            
            seen_labels.append(name)
        except NameError:
            pass 
       
    
    config.label_callbacks = [log_label]            