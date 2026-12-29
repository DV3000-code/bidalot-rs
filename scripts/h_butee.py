def butees():
    j = root.asBuiltJoints.itemByName('Biellettes supérieures - cadre'); k = root.asBuiltJoints.itemByName('Coulisse joue mobile')
    ip = root.motionLinks.createInput(j, k); ip.valueOne = VI(angle(E1)); ip.valueTwo = VI(2*(E1-E0)*TN); ip.isReversed = True
    root.motionLinks.add(ip).name = 'Variation - recul moteur'
