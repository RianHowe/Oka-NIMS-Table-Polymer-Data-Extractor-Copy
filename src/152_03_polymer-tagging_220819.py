def main():
    import sys, os, subprocess, re
    import src_001_basic_210825 as src_1    
    
    indir, outdir = sys.argv[1], sys.argv[2]
    
    all_files = os.listdir(indir)
    
    ext = re.compile(r".*\d\.bioes") #look for files with .bioes extension but not polymer.bioes etc.
    input_files = list(filter(ext.match, all_files))

    julia_file_path = [r".\152_03_Merlin-predict_201210.jl"]
    
    for ix, file in enumerate(input_files)[6:]: #iterates over all table triple .bioes files
    
        print(ix+1, " ", file)
        
        input_file_path = os.path.join(indir, file)
        output_file_path = os.path.join(outdir, file.replace(".bioes", ".polymer.bioes"))
        err_file_path = os.path.join(outdir, file.replace(".bioes", ".error"))
        
        cmd = ["julia"] + julia_file_path + [input_file_path] + [output_file_path] #command line entry which runs julia polymer tagging code

        with open(output_file_path, "w+") as outfile, open(err_file_path, "w+") as errfile:
            subprocess.run(cmd, stdout = outfile, stderr = errfile)

if __name__ == "__main__":
    main()