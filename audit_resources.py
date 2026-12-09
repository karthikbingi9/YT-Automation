"""Read-only inventory of supplied archives; never executes archive content."""
import hashlib
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
archives = {}
for archive in sorted(ROOT.glob('*.zip')):
    with zipfile.ZipFile(archive) as source:
        files = {}
        for item in source.infolist():
            name = item.filename.replace(chr(92), '/')
            parts = pathlib.PurePosixPath(name)
            if parts.is_absolute() or '..' in parts.parts:
                raise ValueError(f'Unsafe archive path: {archive.name}: {name}')
            if not item.is_dir():
                files[name.split('/', 1)[-1]] = hashlib.sha256(source.read(item)).hexdigest()
    archives[archive.name] = {
        'sha256': hashlib.sha256(archive.read_bytes()).hexdigest(),
        'file_count': len(files),
        'files': files,
    }

names = ['Roblox Shorts Skill Suite Ver 1.0.zip', 'Roblox.Shorts.Skill.Suite.Ver.1.0.zip']
a, b = (archives[n]['files'] for n in names)
required_scripts = {
    'roblox-style-video': ('avatar_spec.mjs', 'shot_compiler.mjs', 'drift_check.mjs'),
    'roblox-reels-skill': ('short_qa.py', 'captions.py', 'tts.py', 'words.py'),
}
paths = {path for archive in archives.values() for path in archive['files']}
paths.update(path.relative_to(ROOT).as_posix() for path in ROOT.rglob('*')
             if path.is_file() and path.suffix in {'.py', '.mjs'})
missing = {}
for component, scripts in required_scripts.items():
    absent = [script for script in scripts
              if not any(path.endswith('/scripts/' + script) or path == 'scripts/' + script
                         for path in paths)]
    if absent:
        missing[component] = absent

report = {
    'archives': {k: {'sha256': v['sha256'], 'file_count': v['file_count']} for k, v in archives.items()},
    'skill_suite_same_content': a == b,
    'skill_suite_differing_paths': sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k)),
    'primary_engine': 'Roblox-Shorts-Engine-main.zip',
    'missing_master_prompt_components': list(missing),
    'missing_scripts_by_component': missing,
    'publishing_enabled': False,
}
print(json.dumps(report, indent=2))
