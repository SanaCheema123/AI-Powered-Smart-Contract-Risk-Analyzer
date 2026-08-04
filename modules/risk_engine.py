def analyze_contract(text):


    text=text.lower()


    risks=[]


    if "liability" in text:

        risks.append(
        "Unlimited liability risk detected"
        )


    if "terminate" in text:

        risks.append(
        "Termination clause risk detected"
        )


    if "payment" in text:

        risks.append(
        "Payment terms risk detected"
        )


    if "confidential" in text:

        risks.append(
        "Confidentiality clause requires review"
        )



    score=40+(len(risks)*15)


    if score>95:

        score=95



    return {


    "score":score,


    "risks":risks,


    "recommendations":[

    "Add liability limitation clause",

    "Define termination conditions",

    "Improve payment obligations",

    "Add dispute resolution clause"

    ]


    }