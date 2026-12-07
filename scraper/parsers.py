from bs4 import BeautifulSoup

# cu ce incepe html ul si se termina
start = "', '"
end = "');"

# caractele cu backslashuri
backslash = [("\\n", "\n"), ('\\"', '"'), ("\\'", "'"), ("\\/", "/")]

# ia bucata de hmtl fara alte caractere in plus
def unwrap(text):
	# ia inceputul si sfarsitul de html si le verifica daca sunt bune
	start_html = text.find(start)
	end_html = text.rfind(end)

	if start_html == -1 or end_html == -1:
		return ""

	# ia bucata de html
	html = text[start_html + len(start):end_html]

	# si schimba partea veche cu aia noua de backslashuri
	for old, new in backslash:
		html = html.replace(old, new)

	return html