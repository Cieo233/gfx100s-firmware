"""GFX100S 2.13 单 DAT 构建 R34，使用 Python 标准库和仓库内的页差分。"""
import argparse
from hashlib import sha256
import json
import lzma
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gfx_sd.image import FirmwareImage
from gfx_sd.loader import SdLoader
from gfx_sd.packing import PackedImage

PAGE = 4096
RAM_SIZE = 78_839_808
WORKSPACE = 0x0A300000
EXPECTED = {
    'FFINIT.BIN': '5b91360a1b90046d38922d75d4a4ef6bd60cb21de8bd59c369e0f524d486b387',
    'FFBOOT.BIN': 'e5ddd4b4d932cb2d7b1c46073715e7f8e6ab6e7f39c73032321b6e3e4ae23fe0',
}


def apply_delta(original, records):
    """各页引用固定的原厂映像，允许重定位来源交叠，写入范围互斥。"""
    result = bytearray(original)
    previous = -PAGE
    for dest, origin, mask in struct.iter_unpack('<II4096s', records):
        if dest % PAGE or dest <= previous or max(dest, origin) + PAGE > len(original):
            raise ValueError('R34 页差分地址越界、重叠或未按页排序')
        previous = dest
        base = int.from_bytes(original[origin:origin + PAGE], 'little')
        result[dest:dest + PAGE] = (base ^ int.from_bytes(mask, 'little')).to_bytes(PAGE, 'little')
    return result


def build(dat, output):
    """从原厂段生成扩展应用，重建 DDR 初始化、紧凑还原表和 Fast 读取程序。"""
    config = json.loads((ROOT / 'configs/gfx100s-2.13.json').read_text('utf8'))
    firmware = FirmwareImage(dat, config)
    source = firmware.ram()
    source.extend(bytes(RAM_SIZE - len(source)))
    with lzma.open(ROOT / 'assets/r34/ram.xz') as stream:
        image = apply_delta(source, stream.read())
    del source
    loader = SdLoader(ROOT, config)
    init = bytearray(loader.build(firmware.data, image))
    struct.pack_into('<I', init, 0x478C, WORKSPACE)
    init, packed, stage = PackedImage(ROOT).pack(init, image)
    files = {'FFINIT.BIN': loader.fast(init, stage), 'FFBOOT.BIN': packed}
    for name, data in files.items():
        if sha256(data).hexdigest() != EXPECTED[name]:
            raise ValueError(f'{name} 与 R34 测试基准不一致，已停止输出')
    output.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (output / name).write_bytes(data)
        print(f'{name}  {len(data):,} bytes')
    print(f'GFX100S R34 构建完成  {output.resolve()}')


def main():
    """从项目 inputs 读取，或用 --dat 指定原厂文件。"""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--dat', type=Path, default=ROOT / 'inputs/GXUP0004.DAT')
    cli.add_argument('--output', type=Path, default=ROOT / 'sd/r34')
    args = cli.parse_args()
    try:
        build(args.dat, args.output)
    except (OSError, ValueError, lzma.LZMAError, struct.error) as error:
        cli.error(str(error))


if __name__ == '__main__':
    main()
