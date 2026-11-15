def process(names, last, notStartingWith):
    names =names.split(", ")
    if last in names:
        lastIndex = names.index(last)
        names =names[:lastIndex + 1]
    else:
        pass
    
    lastarr = filter(lambda x: x[:len(notStartingWith)] != notStartingWith , names)
    return list(lastarr)    