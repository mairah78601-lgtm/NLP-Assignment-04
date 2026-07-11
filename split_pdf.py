from PyPDF2 import PdfReader, PdfWriter
import os


# PDF name : Output folder name
pdf_files = {
    "healthcare.pdf": "Healthcare",
    "CorporateFinance.pdf": "Corporate_Finance",
    "Education.pdf": "Education",
    "Information_Technology.pdf": "Information_Technology"
}


# Split each PDF into 10 parts
num_parts = 10


for pdf_path, output_folder in pdf_files.items():

    print("\nProcessing:", pdf_path)

    os.makedirs(output_folder, exist_ok=True)

    reader = PdfReader(pdf_path)

    total_pages = len(reader.pages)

    pages_per_part = total_pages // num_parts

    start = 0


    for i in range(num_parts):

        writer = PdfWriter()

        if i == num_parts - 1:
            end = total_pages
        else:
            end = start + pages_per_part


        for page_num in range(start, end):
            writer.add_page(reader.pages[page_num])


        output_file = os.path.join(
            output_folder,
            f"{output_folder}_{i+1}.pdf"
        )


        with open(output_file, "wb") as f:
            writer.write(f)


        print(output_file, "created")

        start = end


print("\nAll PDFs split successfully!")