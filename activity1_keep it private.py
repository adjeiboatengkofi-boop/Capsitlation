class myClass:
     _privateVar=27;
     def privmeth(self):
          print('I am inside class myClass')
     def hello(self):
          print('private Variable value:',myClass._privatVar)
foo=myClass()
foo.hello()
foo._privMeth