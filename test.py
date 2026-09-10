# Simple testing script to load my Flex XML file and see if any warnings or errors happen

from ibflex import parser

response = parser.parse("flex.xml")

print(response.FlexStatements)
