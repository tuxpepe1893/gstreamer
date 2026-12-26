"""Write an in-memory ProRes header comparison test for gstreamer-1.0 to stdout."""
from pathlib import Path
import sys


def generate():
    here = Path(__file__).resolve()
    source = (here.parents[3] / 'gst/matroska/matroska-demux.c').read_text()
    template = here.with_suffix('.c.in').read_text()
    name = 'gst_matroska_demux_add_prores_header'
    start = source.index('static GstFlowReturn\n' + name + ' (')
    helper = source[start:source.index('\n}\n', start) + 3]
    # Isolate metadata propagation. Both versions count the eight header bytes.
    begin = helper.index('  /* gst_buffer_append retains metadata')
    end = helper.index('  *buf = gst_buffer_append', begin)
    reference = helper[:begin] + helper[end:]
    return template.replace('@ORIGINAL@', reference.replace(name, 'original')).replace(
        '@CHANGED@', helper.replace(name, 'changed'))


if __name__ == '__main__':
    sys.stdout.write(generate())
