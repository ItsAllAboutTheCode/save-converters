# Tales of Vesperia Save Converter
Save Converter for Tales of Vesperia.  
Supports Conversion between PS3, PS4, PC and Nintendo Switch saves

## Usage
Information on supported options can be found by running the following command from the root of the repo.
```bash
python save_converter.py tales-of-vesperia --help
```

### Example
#### Convert PS3 -> PC Vesperia Save
```bash
python save_converter.py tales-of-vesperia convert --convert-format=ps3-to-pc -i <path-to-ps3-save> -o <path-to-store-pc-save>
```

#### Convert PC -> PS3 Vesperia Save
```bash
python save_converter.py tales-of-vesperia convert --convert-format=pc-to-ps3 -i <path-to-pc-save> -o <path-to-store-ps3-save>
```


#### Convert NSW (Nintendo Switch) -> PC Vesperia Save
```bash
python save_converter.py tales-of-vesperia convert --convert-format=nsw-to-pc -i <path-to-nsw-save> -o <path-to-store-pc-save>
```

#### Convert PC -> NSW (Nintendo Switch) Vesperia Save
```bash
python save_converter.py tales-of-vesperia convert --convert-format=pc-to-nsw -i <path-to-pc-save> -o <path-to-store-nsw-save>
```

Example of PC to Switch conversion
```bash
python save_converter.py tales-of-vesperia convert --convert-format=pc-to-nsw -i "<Steam-folder>/userdata/<user-id>/738540/remote/TLSaveData0_12" -o "<SwitchRoot>/<SavePath>/TLSaveData0-00"
```

---
### Note
The save file header has been modified in minimal fashion as to make a round trip conversion PS3 <-> PC possible when the `--no-patch-dlc-item-checks` option is used.  
Therefore the saves in the load menu will look awkward, however the saves should load correctly and once resaved the header will be fixed for the appropriate platform.

The [](./cheat_tables) folder also contains a cheat table for patching the DLC item checks when loading a Vesperia save as well.  
This can be used in conjunction with the `--no-patch-dlc-item-checks` to allow a converted PS3 -> PC save that is round trip-able to be loaded on PC if it contains DLC.

## Credits
#### AdmiralCurtiss [HyoutaTools](https://github.com/AdmiralCurtiss/HyoutaTools) repo
* Used to learn about the save format as well as to get a list of Title IDs
* For the  implementation of the TLZC Compression / Decompression Algorithm
