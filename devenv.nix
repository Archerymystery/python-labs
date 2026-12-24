{ pkgs, ... }:

{

  languages.python = {
    enable = true;
    venv = {
      enable = true;
      requirements = ''
                        notebook
                        numpy
                        pandas
                        matplotlib
                ucimlrepo
        dask
        pyarrow
        python-calamine
      '';
    };
  };
}
