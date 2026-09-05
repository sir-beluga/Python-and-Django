def changeCase(case):
    def internal():
        return case().upper()
    return internal


@changeCase
def human():
    return "Hello I am a human"

@changeCase
def animal():
    return "I am an animal"


print(animal())
print(human())