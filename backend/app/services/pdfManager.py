import pdfplumber # Python library to extract text, tables data from PDF files

# to get text from pdf, takes in file location as parameter
def extract_text_from_pdf(file_path: str):
    # to hold text extracted from PDF
    text = ""

    # open file location with pdfplumber so Python accesses page 
    with pdfplumber.open(file_path) as pdf: # with helps ensure file is closed after using

    # to go thru pages in PDF one at time
        for page in pdf.pages:
            # extract_text(pdfplumber method) used to extract readable text stored in page text variable
            page_text = page.extract_text()

            # if it cant extract
            # check if page text has something
            # if true, execute next line
            # if false, skip if block and go to next page
            if page_text:
                text += page_text + "\n"
        # return extracted text, send back result to application calling function
        return text

    # main.py uses = extracttext from pdf(temp file), passing to parser
    # resume = parse_resume_text(text)
    # so pdf manager extracts text, parser interprets text and finds applicant info

    