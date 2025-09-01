from setuptools import setup, find_packages

version = '0.1'

setup(
	name = 'tappy',
	version = version,
	packages = ['tappy'],
	entry_points = {
		'console_scripts' : [
			'tappy4md=tappy.tappy4md:main'
		]
	}
)

