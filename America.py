def america(letters):
    india={'A':'N','B':'O','C':'P','D':'Q','E':'R','F':'S','G':'T','H':'U','I':'V','J':'W','K':'X','L':'Y','M':'Z'
        ,'N':'A','O':'B','P':'C','Q':'D','R':'E','S':'F','T':'G','U':'H','V':'I','W':'J','X':'K','Y':'L','Z':'M'}
    result="".join(india.get(i,i) for i in letters)
    return result
print(america("HELLO INDIA"))
# URYYB VAQVN