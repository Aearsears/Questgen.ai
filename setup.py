from distutils.core import setup

setup(name='Questgen',
      version='1.0.0',
      description='Question generator from any text',
      author='Questgen contributors',
      author_email='vaibhavtiwarifu@gmail.com',
      packages=['Questgen', 'Questgen.encoding', 'Questgen.mcq'],
      url="https://github.com/ramsrigouthamg/Questgen.ai",
      install_requires=[
         
           'torch==2.8.0',
           'transformers==4.53.0',
           'pytorch_lightning==0.8.1',
           'sense2vec==1.0.3',
           'strsim==0.0.3',
           'six==1.15.0',
           'networkx==2.4.0',
           'numpy',
           'scipy',
           'scikit-learn',
           'unidecode==1.1.1',
           'future==1.0.0',
           'joblib==1.2.0',
           'spacy==2.2.4',
           'pytz==2020.1',
           'python-dateutil==2.8.1',
           'boto3==1.14.40',
           'flashtext==2.7',
           'pandas'
      ],
      package_data={'Questgen': ['questgen.py', 'mcq.py', 'train_gpu.py', 'encoding.py']}
      )
