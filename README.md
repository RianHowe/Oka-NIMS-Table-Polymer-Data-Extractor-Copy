# table-polymer-data-extractor
2021/12/24<br>
The programs were modified to extract the additional data of the table caption, footnote, and related table cell data.<br>
2022/08/24<br>
Replaced Julia script with Python script to iterate over all .bioes files in target directory.<br>


## Requirements
[Merlin](https://github.com/hshindo/Merlin.jl)


## How to use (command lines)
#### Polymer data extraction from tables
python 152_01_xml_g_211224.py [input-dir (including .xml)] [output-dir]<br>
<br>
python 152_02_format-table-triple_g_211224.py [input dir (including .tsv)] [output-dir]<br>
<br>
python 152_03_polymer-tagging_220819.py [input dir (including unprocessed .bioes files)] [output-dir] <br>
<br>
python 152_04_property-specifier-search_g_211224.py [input dir (including .polymer.bioes] [output-dir] [index-term-file(e.g. Tg.txt)] [stop-word-file(e.g. Tg_NG.txt)] <br> 
<br>
python 152_05_table-data-extract_g_211224.py [input dir (including all.dat & .polymer.property.bioes)]  [output-dir]<br>
<br>


***<br>
It is necessary to put all files in the src folder in the same folder.<br>
***<br>
