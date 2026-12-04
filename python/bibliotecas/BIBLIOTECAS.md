# Bibliotecas por seção do SISTEMA - PPCPM

Gerado por `gerar_python.py` a partir de `ppcpm/bibliotecas.py`.

**Hoje o sistema abre sem nenhuma biblioteca** (só o Python). As bibliotecas abaixo são para os programas
que vão sendo passados para Python. Instale uma vez em cada PC com `INSTALAR_BIBLIOTECAS.bat`
(ou sem internet, com a pasta `pacotes`, veja o README).

## Por seção

| Seção do sistema | Arquivo | Bibliotecas |
|---|---|---|
| Núcleo — Login, Tela inicial, banco Supabase, Arquivos do PC (pastas, compactados e Acesso rápido do Windows) e atualização automática | `nucleo.txt` | nenhuma obrigatória (opcional: py7zr, rarfile, waitress, pywin32) |
| Produção › Agrupador ¦ Base | `pg2.txt` | pandas, openpyxl, xlrd, pyxlsb, dbfread, numpy, pymupdf, pypdf (opcional: pywin32) |
| Produção › Roteirização produção | `pg3.txt` | pandas, openpyxl, XlsxWriter |
| Produção › Impressão Casada - ERP | `pg4.txt` | pandas, openpyxl, xlrd, pyxlsb, dbfread, numpy, pymupdf, pypdf |
| Produção › Impressão Casada ¦ Multi obra | `pg5.txt` | pandas, openpyxl, xlrd, pyxlsb, dbfread, numpy, pymupdf, pypdf |
| Produção › Impressão Grupo - LIC | `pg6.txt` | pandas, openpyxl, xlrd, pyxlsb, dbfread, numpy, pymupdf, pypdf |
| Produção › Impressão - FLUXO 04 | `pg7.txt` | pandas, openpyxl, xlrd, pyxlsb, dbfread, numpy, pymupdf, pypdf |
| Produção › Impressão - Centro de Serviço | `pg23.txt` | pandas, openpyxl, xlrd, pyxlsb, dbfread, numpy, pymupdf, pypdf |
| Processo de validação › Análise da DBF X Focco - ERP | `pg1.txt` | pandas, openpyxl, XlsxWriter, xlrd, pyxlsb, dbfread, lxml, pypdf, pdfplumber |
| Gerenciador de Roteiros › Gerar relatórios das ordens | `pg13.txt` | pandas, openpyxl, XlsxWriter, xlrd, lxml, ezdxf (opcional: Pillow) |
| Área de impressão › Engenharia (desenhos PDF) | `pg14.txt` | pypdf, pywin32 (opcional: py7zr, rarfile) |
| Gerenciador de Roteiros › Alteração de Roteiros | `pg10.txt` | pandas, openpyxl, XlsxWriter, xlrd |
| Gerenciador de Roteiros › Gerenciamento de roteiro - ERP | `pg15.txt` | openpyxl (opcional: playwright) |
| Gerenciador de Roteiros › Acesso ao Intranet | `pg11.txt` | requests |
| Área de impressão › Impressão de Etiquetas | `pg12.txt` | pandas, openpyxl, xlrd, dbfread, reportlab, pywin32 |
| Preparação fábrica › Visualizador DXF | `pg16.txt` | PyQt5, ezdxf, numpy, pyqtgraph |
| Preparação fábrica › Espelhar DXF | `pg17.txt` | PyQt5, ezdxf, numpy (opcional: pymupdf) |
| Preparação fábrica › Corte Inteligente | `pg18.txt` | PyQt5, ezdxf |
| Preparação fábrica › Renomear DXF | `pg19.txt` | PyQt5 |
| Preparação fábrica › Conversor CAM → DXF | `pg20.txt` | PyQt5, ezdxf |
| Preparação fábrica › Criar Pasta / Auditoria | `pg21.txt` | PyQt5, openpyxl |
| Preparação fábrica › Roteirizador DXF | `pg22.txt` | ezdxf, numpy, openpyxl, pandas, xlrd (opcional: Pillow) |

## O que cada biblioteca faz

| Biblioteca | Para que serve no sistema |
|---|---|
| `py7zr` | Abrir arquivos compactados .7z como pasta |
| `rarfile` | Abrir arquivos .rar como pasta (precisa do 7-Zip ou WinRAR no PC) |
| `waitress` | Servidor mais forte quando muitos usuários acessam pela rede |
| `pywin32` | Imprimir direto na Zebra ZD220 (ZPL), listar impressoras e ler/fixar pastas no Acesso rápido do Windows |
| `pandas` | Tabelas: ler, cruzar, somar e filtrar planilhas e DBF com rapidez |
| `openpyxl` | Ler e gravar Excel .xlsx (mantém abas e formatação) |
| `xlrd` | Ler Excel antigo .xls |
| `pyxlsb` | Ler Excel binário .xlsb |
| `dbfread` | Ler arquivos .DBF (CNC/ERP) |
| `numpy` | Contas rápidas com as tabelas dos programas de Produção |
| `pymupdf` | Ler e montar os PDFs das ordens e dos CNCs (Impressão Casada, Multi obra, Grupo LIC, Fluxo 04) |
| `pypdf` | Juntar, separar e reordenar páginas de PDF (ordens, impressão casada) |
| `XlsxWriter` | Gerar o Excel de saída com cores (verde/vermelho), larguras e filtros |
| `lxml` | Ler o export do FOCCO que vem como .xls em HTML |
| `pdfplumber` | Ler texto e tabelas de dentro do PDF (conferência do PDF gerado) |
| `ezdxf` | Ler os arquivos DXF roteirizados (peças, medidas) direto no Python |
| `Pillow` | Colocar a logo da Projeart nas abas do relatório do Roteirizador (sem ela a logo sai só como a letra P) |
| `playwright` | Abrir o intranet já com a planilha de roteiro anexada (usa o Edge ou o Chrome do PC) |
| `requests` | Enviar arquivos para a Intranet PCP |
| `reportlab` | Gerar PDF (etiquetas centralizadas, relatórios) |
| `PyQt5` | Janelas dos apps da Preparação fábrica (Visualizador, Espelhar, Corte Inteligente, Renomear, Conversor CAM, Auditoria) |
| `pyqtgraph` | Desenho rápido do DXF no Visualizador DXF (zoom e enquadrar) |
