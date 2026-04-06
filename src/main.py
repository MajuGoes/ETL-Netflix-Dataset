import pandas as pd
import os
import glob #manipula diretórios e nomes de arquivos em massa (trabalhará com arquivos data -> raw)

folder_path = 'src\\data\\raw'
output_path = 'src\\data\\ready'

excel_files = glob.glob(os.path.join(folder_path, '*.xlsx'))

if(not excel_files):
    print("Nenhum arquivo foi encontrado!")
else:
    data_frames = []
    for excel_file in excel_files:
        try:
            data_frame_temp = pd.read_excel(excel_file)

            file_name = os.path.basename(excel_file)

            if 'brasil' in file_name.lower():
                data_frame_temp['Location'] = 'brasil'
            elif 'france' in file_name.lower():
                data_frame_temp['Location'] = 'france'
            elif 'italian' in file_name.lower():
                data_frame_temp['Location'] = 'italian'

            data_frame_temp['Campaign'] = data_frame_temp['utm_link'].str.extract(r'utm_campaign=(.*)')

            data_frame_temp['File Name'] = file_name
            
            data_frames.append(data_frame_temp)
            
        except Exception as e:
            print(f"Erro ao ler o arquivo {excel_file}: {e}")

if(data_frames):
    result = pd.concat(data_frames, ignore_index = True)
    output_file = os.path.join(output_path, 'transformedFile.xlsx')
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    result.to_excel(writer, index=False)
    writer._save()
else:
    print("Nenhum dado para ser salvo")