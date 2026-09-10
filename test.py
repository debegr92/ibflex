# Simple testing script to load my Flex XML file and see if any warnings or errors happen

from ibflex import parser

response = parser.parse("flex.xml")

print(response.FlexStatements)

for fxt in response.FlexStatements[0].FxTransactions:
    for fxl in fxt.FxClosedLots:
        print(fxl)

for t in response.FlexStatements[1].Trades:
    for lot in t.Lots:
        print(lot)
