import argparse
from PyPDF2 import PdfReader, PdfWriter

def rotate_pdf_pages(input_pdf_path, output_pdf_path, pages_to_rotate, rotation_angle):
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()
    for i, page in enumerate(reader.pages):
        if i + 1 in pages_to_rotate:
            page.rotate(rotation_angle)
        writer.add_page(page)
    
    with open(output_pdf_path, 'wb') as output_file:
        writer.write(output_file)
    
    print(f"\n#########################################################################################\nPáginas {pages_to_rotate} rotacionadas em {rotation_angle} graus e salvas em {output_pdf_path}\n#########################################################################################\n")
    
def main():
    parser = argparse.ArgumentParser(description='Rotaciona páginas específicas de um arquivo PDF.')
    parser.add_argument('input_pdf', help='Caminho para o arquivo PDF de entrada.')
    parser.add_argument('output_pdf', help='Caminho para o arquivo PDF de saída.')
    parser.add_argument('--pages', type=str, required=True, help='Números das páginas a serem rotacionadas, separados por vírgula (ex: "1,3,5").')
    parser.add_argument('--angle', type=int, choices=[90, 180, 270], default=90, help='Ângulo de rotação (90, 180 ou 270 graus). Padrão é 90.')
    
    args = parser.parse_args()
    pages_to_rotate = [int(p.strip()) for p in args.pages.split(',')]
    rotate_pdf_pages(args.input_pdf, args.output_pdf, pages_to_rotate, args.angle)
    
if __name__ == '__main__':
    main()