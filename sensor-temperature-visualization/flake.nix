# Author: Лада Косова
{
  description = "Reproducible research environment for sensor temperature visualization";

  inputs.nixpkgs.url = "path:/nix/store/l7wvb6rqjjxidjdk9yv9p1a075lvjhq9-nixos-25.11/nixos";

  outputs = { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];

      forAllSystems = function:
        nixpkgs.lib.genAttrs systems
          (system: function nixpkgs.legacyPackages.${system});

      analysisPython = pkgs:
        pkgs.python311.withPackages (packages: with packages; [
          numpy
          pandas
          scipy
          matplotlib
          pytest
        ]);
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShellNoCC {
          packages = [
            (analysisPython pkgs)
            pkgs.black
            pkgs.ruff
            pkgs.gnumake
            pkgs.pandoc
            pkgs.typst
            pkgs.jq
            pkgs.shellcheck
          ];

          shellHook = ''
            export MATPLOTLIBRC="$PWD/styles/scientific.mplstyle"
            export PYTHONPATH="$PWD/scripts''${PYTHONPATH:+:$PYTHONPATH}"
            export MPLBACKEND=Agg
            printf '%s\n' "Sensor research environment ready (author: Лада Косова)"
          '';
        };
      });

      apps = forAllSystems (pkgs:
        let
          python = analysisPython pkgs;
        in
        {
          prepare-data = {
            type = "app";
            program = "${pkgs.writeShellScript "prepare-sensor-data" ''
              exec ${python}/bin/python ./scripts/build_daily_csv.py
            ''}";
          };
        });
    };
}
