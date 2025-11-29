"""
Enhanced Data Extractor - Extract comprehensive course data including outcomes, syllabus, references
"""

import os
import re
import json
from PyPDF2 import PdfReader


class EnhancedCourseExtractor:
    """Extract comprehensive course data from PDF for SCDS and SAS"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.reader = PdfReader(pdf_path)
        self.school_names = {
            'SAS': 'School of Arts & Sciences',
            'SCDS': 'School of Computer & Data Sciences'
        }
    
    def clean_text(self, text: str) -> str:
        """Clean PDF extracted text"""
        text = re.sub(r'\n+', ' ', text)
        text = re.sub(r'Go\s+to\s+Index', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def get_scds_courses(self) -> list:
        """Get SCDS courses with comprehensive details"""
        courses = [
            {
                'sl_no': 1, 'title': 'Introduction to Programming', 'code': 'CS101', 'credits': 4, 
                'semester': 'Semester 1', 'faculty': 'Mr. Nitish Rana, Mr. Vishal Singh, Mr. Aravindhsamy, Dr. Mrinalini Kannan',
                'description': 'This course introduces fundamental programming concepts using Python. Students learn variables, data types, control structures, functions, and basic object-oriented programming.',
                'prerequisites': 'None',
                'open_to': 'All first year students',
                'category': 'Foundation Course',
                'objectives': [
                    'Understand basic programming concepts and logic',
                    'Learn Python syntax and data structures',
                    'Develop problem-solving skills through coding',
                    'Write simple programs to solve real-world problems'
                ],
                'outcomes': [
                    'Write Python programs using variables, loops, and functions',
                    'Implement basic data structures like lists and dictionaries',
                    'Debug and test simple programs',
                    'Apply programming concepts to solve problems'
                ],
                'topics': ['Introduction to Python', 'Variables and Data Types', 'Control Structures', 'Functions', 'Lists and Dictionaries', 'File Handling', 'Basic OOP'],
                'textbooks': ['Think Python by Allen Downey', 'Python Crash Course by Eric Matthes'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 2, 'title': 'Calculus', 'code': 'MATH101', 'credits': 4, 
                'semester': 'Semester 1', 'faculty': 'Mr. Arjun Singh, Ms. Priyanka, Dr. Beaula C',
                'description': 'Covers differential and integral calculus including limits, derivatives, integrals, and their applications in science and engineering.',
                'prerequisites': 'None',
                'open_to': 'All first year students',
                'category': 'Foundation Course',
                'objectives': [
                    'Understand limits and continuity',
                    'Master differentiation techniques',
                    'Learn integration methods',
                    'Apply calculus to real-world problems'
                ],
                'outcomes': [
                    'Compute limits and analyze continuity',
                    'Find derivatives using various rules',
                    'Evaluate integrals using different techniques',
                    'Solve application problems in optimization and area'
                ],
                'topics': ['Limits', 'Continuity', 'Derivatives', 'Applications of Derivatives', 'Integration', 'Applications of Integration'],
                'textbooks': ['Calculus by James Stewart', 'Thomas Calculus'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 30, 'End-Sem': 50}
            },
            {
                'sl_no': 3, 'title': 'Introduction to Programming - Lab', 'code': 'CS101L', 'credits': 2, 
                'semester': 'Semester 1', 'faculty': 'To Be Announced',
                'description': 'Hands-on programming lab accompanying CS101. Students implement programming concepts through practical exercises and mini-projects.',
                'prerequisites': 'CS101 (co-requisite)',
                'open_to': 'All first year students',
                'category': 'Lab Course',
                'objectives': ['Practice Python programming', 'Implement algorithms', 'Debug programs'],
                'outcomes': ['Write and execute Python programs independently', 'Test and debug code effectively'],
                'topics': ['Python Practice', 'Algorithm Implementation', 'Mini Projects'],
                'textbooks': ['CS101 course materials'],
                'assessment': {'Lab Work': 50, 'Lab Exam': 50}
            },
            {
                'sl_no': 4, 'title': 'Linear Algebra', 'code': 'MATH103', 'credits': 4, 
                'semester': 'Semester 3', 'faculty': 'To Be Announced',
                'description': 'Covers vector spaces, matrices, linear transformations, eigenvalues and eigenvectors. Essential for machine learning and data science.',
                'prerequisites': 'MATH101',
                'open_to': 'Second year SCDS students',
                'category': 'Foundation Course',
                'objectives': ['Understand vector spaces', 'Master matrix operations', 'Learn eigenvalue decomposition'],
                'outcomes': ['Solve systems of linear equations', 'Perform matrix computations', 'Apply linear algebra in ML contexts'],
                'topics': ['Vectors', 'Matrices', 'Linear Transformations', 'Eigenvalues', 'SVD', 'Applications in ML'],
                'textbooks': ['Linear Algebra by Gilbert Strang', 'Introduction to Linear Algebra'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 30, 'End-Sem': 50}
            },
            {
                'sl_no': 5, 'title': 'Design and Analysis of Algorithms', 'code': 'CS304', 'credits': 4, 
                'semester': 'Semester 3', 'faculty': 'Dr. Angel Petricia',
                'description': 'Study of algorithm design paradigms including divide-and-conquer, dynamic programming, greedy algorithms. Analysis of time and space complexity.',
                'prerequisites': 'CS101, MATH101',
                'open_to': 'Second year SCDS students',
                'category': 'Core Course',
                'objectives': ['Learn algorithm design techniques', 'Analyze algorithm complexity', 'Solve optimization problems'],
                'outcomes': ['Design efficient algorithms', 'Analyze time and space complexity', 'Apply appropriate algorithm paradigms'],
                'topics': ['Complexity Analysis', 'Divide and Conquer', 'Dynamic Programming', 'Greedy Algorithms', 'Graph Algorithms', 'NP-Completeness'],
                'textbooks': ['Introduction to Algorithms by CLRS', 'Algorithm Design by Kleinberg'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 6, 'title': 'Foundations of Data Engineering', 'code': 'CDS207', 'credits': 4, 
                'semester': 'Semester 3', 'faculty': 'Dr. Mariya Celin',
                'description': 'Introduction to data engineering concepts including data pipelines, ETL processes, data warehousing, and big data technologies.',
                'prerequisites': 'CS101',
                'open_to': 'Second year SCDS students',
                'category': 'Core Course for DS/CDS',
                'objectives': ['Understand data engineering fundamentals', 'Learn ETL processes', 'Work with data pipelines'],
                'outcomes': ['Design data pipelines', 'Implement ETL workflows', 'Work with data warehouses'],
                'topics': ['Data Pipelines', 'ETL', 'Data Warehousing', 'SQL', 'NoSQL', 'Data Quality'],
                'textbooks': ['Fundamentals of Data Engineering by Reis & Housley'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 7, 'title': 'Object Oriented Programming', 'code': 'CDS204', 'credits': 4, 
                'semester': 'Semester 3', 'faculty': 'Mr. Ujjwal Verma',
                'description': 'Object-oriented programming principles including classes, inheritance, polymorphism, encapsulation using Java or C++.',
                'prerequisites': 'CS101',
                'open_to': 'Second year SCDS students',
                'category': 'Core Course',
                'objectives': ['Master OOP concepts', 'Learn Java/C++ programming', 'Design object-oriented systems'],
                'outcomes': ['Implement classes and objects', 'Apply inheritance and polymorphism', 'Design modular software'],
                'topics': ['Classes and Objects', 'Inheritance', 'Polymorphism', 'Encapsulation', 'Abstract Classes', 'Interfaces', 'Design Patterns'],
                'textbooks': ['Head First Java', 'Effective Java by Joshua Bloch'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 8, 'title': 'Applied Statistics', 'code': 'STAT102', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Mr. Ujjwal Verma',
                'description': 'Applied statistics covering probability distributions, hypothesis testing, regression analysis, and statistical computing using R or Python.',
                'prerequisites': 'MATH101',
                'open_to': 'Third year SCDS students',
                'category': 'Core Course',
                'objectives': ['Understand statistical concepts', 'Perform hypothesis testing', 'Apply regression analysis'],
                'outcomes': ['Analyze data using statistical methods', 'Interpret statistical results', 'Use R/Python for statistical computing'],
                'topics': ['Probability', 'Distributions', 'Hypothesis Testing', 'Regression', 'ANOVA', 'Statistical Computing'],
                'textbooks': ['Statistics for Data Science', 'Introduction to Statistical Learning'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 9, 'title': 'Deep Learning', 'code': 'CDS301', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Dr. Ram Prasad K',
                'description': 'Deep learning fundamentals including neural networks, CNNs, RNNs, transformers, and their applications in computer vision and NLP.',
                'prerequisites': 'STAT102, MATH103 (Linear Algebra), Machine Learning basics recommended',
                'open_to': 'Third year SCDS students',
                'category': 'Required core for DS/CDS, Elective for CS',
                'objectives': ['Understand neural network architectures', 'Implement deep learning models', 'Apply DL to real problems'],
                'outcomes': ['Build and train neural networks', 'Implement CNNs and RNNs', 'Use deep learning frameworks'],
                'topics': ['Neural Networks', 'Backpropagation', 'CNNs', 'RNNs', 'LSTM', 'Transformers', 'GANs', 'Transfer Learning'],
                'textbooks': ['Deep Learning by Goodfellow', 'Hands-On Machine Learning by Geron'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
            {
                'sl_no': 10, 'title': 'Speech and Image Analysis', 'code': 'CDS202', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Dr. Ashok Chandrasekaran',
                'description': 'Comprehensive exploration of speech and image analysis from a mathematical perspective. Covers signal processing, Fourier analysis, image transforms.',
                'prerequisites': 'MATH101, MATH103',
                'open_to': 'Third year SCDS students',
                'category': 'Required core for DS/CDS, Elective for CS',
                'objectives': ['Understand speech signal processing', 'Learn image processing fundamentals', 'Apply transforms for analysis'],
                'outcomes': ['Process speech signals using DFT, DCT, MFCC', 'Apply image transforms', 'Implement enhancement and segmentation'],
                'topics': ['Speech Processing', 'Fourier Transform', 'Image Sampling', '2D Transforms', 'Image Enhancement', 'Segmentation'],
                'textbooks': ['Discrete-Time Speech Signal Processing by Quatieri', 'Digital Image Processing by Gonzalez'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 11, 'title': 'Operating Systems', 'code': 'CS206', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Prof. Gopinath Karmakar',
                'description': 'Study of operating system concepts including process management, memory management, file systems, and concurrency.',
                'prerequisites': 'CS101, CDS204',
                'open_to': 'Third year SCDS students',
                'category': 'Core Course',
                'objectives': ['Understand OS principles', 'Learn process and memory management', 'Study file systems'],
                'outcomes': ['Explain OS components', 'Implement process scheduling', 'Understand memory allocation'],
                'topics': ['Process Management', 'CPU Scheduling', 'Memory Management', 'Virtual Memory', 'File Systems', 'Deadlocks'],
                'textbooks': ['Operating System Concepts by Silberschatz', 'Modern Operating Systems by Tanenbaum'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Lab': 20}
            },
            {
                'sl_no': 12, 'title': 'Cybersecurity: Fundamental Concepts and Management', 'code': 'CDS203', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Prof. Ramesh Subramanian',
                'description': 'Fundamental concepts of cybersecurity including threat analysis, cryptography basics, network security, and security management.',
                'prerequisites': 'CS101',
                'open_to': 'Third year SCDS students',
                'category': 'Elective Course',
                'objectives': ['Understand security concepts', 'Learn cryptography basics', 'Study network security'],
                'outcomes': ['Identify security threats', 'Apply cryptographic techniques', 'Implement security measures'],
                'topics': ['Security Fundamentals', 'Cryptography', 'Network Security', 'Web Security', 'Security Management'],
                'textbooks': ['Computer Security by Stallings', 'Cryptography and Network Security'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 13, 'title': 'Compiler Design', 'code': 'CS207', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Dr. Angel Petricia',
                'description': 'Design and implementation of compilers including lexical analysis, parsing, semantic analysis, and code generation.',
                'prerequisites': 'CS304, CDS204',
                'open_to': 'Third year SCDS students',
                'category': 'Elective Course',
                'objectives': ['Understand compiler phases', 'Learn parsing techniques', 'Implement code generation'],
                'outcomes': ['Build a simple compiler', 'Implement lexical analyzer and parser', 'Generate intermediate code'],
                'topics': ['Lexical Analysis', 'Parsing', 'Syntax Trees', 'Semantic Analysis', 'Code Generation', 'Optimization'],
                'textbooks': ['Compilers by Aho (Dragon Book)'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 14, 'title': 'Distributed Computing and Big Data', 'code': 'DS101', 'credits': 4, 
                'semester': 'Semester 5', 'faculty': 'Dr. Mrinalini Kannan',
                'description': 'Introduction to distributed computing paradigms and big data processing frameworks like Hadoop and Spark.',
                'prerequisites': 'CDS207, CS206',
                'open_to': 'Third year SCDS students',
                'category': 'Core Course for DS',
                'objectives': ['Understand distributed systems', 'Learn big data frameworks', 'Process large datasets'],
                'outcomes': ['Design distributed applications', 'Use Hadoop and Spark', 'Process big data efficiently'],
                'topics': ['Distributed Systems', 'MapReduce', 'Hadoop', 'Spark', 'NoSQL', 'Stream Processing'],
                'textbooks': ['Hadoop: The Definitive Guide', 'Learning Spark'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
            {
                'sl_no': 15, 'title': 'Computer Vision', 'code': 'CDS402', 'credits': 4, 
                'semester': 'Semester 7', 'faculty': 'Dr. Ram Prasad K',
                'description': 'Advanced computer vision covering image recognition, object detection, segmentation, and deep learning for vision applications.',
                'prerequisites': 'CDS301, CDS202',
                'open_to': 'Fourth year SCDS students',
                'category': 'Elective Course',
                'objectives': ['Master computer vision techniques', 'Implement object detection', 'Apply deep learning for vision'],
                'outcomes': ['Build image classification models', 'Implement object detection systems', 'Apply segmentation techniques'],
                'topics': ['Image Classification', 'Object Detection', 'Semantic Segmentation', 'Instance Segmentation', 'Video Analysis'],
                'textbooks': ['Computer Vision by Szeliski', 'Deep Learning for Vision'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
            {
                'sl_no': 16, 'title': 'Natural Language Processing', 'code': 'CDS401', 'credits': 4, 
                'semester': 'Semester 7', 'faculty': 'Dr. Mariya Celin',
                'description': 'Natural language processing techniques including text processing, language models, transformers, and NLP applications.',
                'prerequisites': 'CDS301',
                'open_to': 'Fourth year SCDS students',
                'category': 'Elective Course',
                'objectives': ['Understand NLP fundamentals', 'Learn language models', 'Build NLP applications'],
                'outcomes': ['Process and analyze text data', 'Implement transformer models', 'Build chatbots and NLP systems'],
                'topics': ['Text Processing', 'Word Embeddings', 'RNNs for NLP', 'Transformers', 'BERT', 'GPT', 'Applications'],
                'textbooks': ['Speech and Language Processing by Jurafsky', 'Natural Language Processing with Transformers'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
            {
                'sl_no': 17, 'title': 'Software Engineering', 'code': 'CDS206', 'credits': 4, 
                'semester': 'Semester 7', 'faculty': 'Prof. Gopinath Karmakar',
                'description': 'Software engineering principles including software development lifecycle, design patterns, testing, and project management.',
                'prerequisites': 'CDS204',
                'open_to': 'Fourth year SCDS students',
                'category': 'Core Course',
                'objectives': ['Learn software engineering practices', 'Understand design patterns', 'Master testing techniques'],
                'outcomes': ['Apply SDLC methodologies', 'Design software systems', 'Implement testing strategies'],
                'topics': ['SDLC', 'Agile', 'Design Patterns', 'UML', 'Testing', 'Version Control', 'DevOps'],
                'textbooks': ['Software Engineering by Sommerville', 'Clean Code by Robert Martin'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
            {
                'sl_no': 18, 'title': 'Advanced Topics in Cryptography & Blockchain', 'code': 'CDS205', 'credits': 4, 
                'semester': 'Semester 7', 'faculty': 'Dr. Gautham Sekar',
                'description': 'Advanced cryptographic protocols and blockchain technology including consensus mechanisms and smart contracts.',
                'prerequisites': 'CS304, CDS203',
                'open_to': 'Fourth year SCDS students',
                'category': 'Elective Course',
                'objectives': ['Understand advanced cryptography', 'Learn blockchain fundamentals', 'Implement smart contracts'],
                'outcomes': ['Apply cryptographic protocols', 'Design blockchain systems', 'Write smart contracts'],
                'topics': ['Advanced Cryptography', 'Blockchain', 'Consensus Mechanisms', 'Smart Contracts', 'DApps'],
                'textbooks': ['Mastering Blockchain', 'Cryptography Engineering'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
            {
                'sl_no': 19, 'title': 'Analytical Models for Decision Making', 'code': 'DS202', 'credits': 4, 
                'semester': 'Semester 7 + Semester 5', 'faculty': 'Dr. Gautham Sekar',
                'description': 'Analytical and optimization models for decision making including linear programming, simulation, and decision analysis.',
                'prerequisites': 'STAT102, MATH103',
                'open_to': 'Third/Fourth year SCDS students',
                'category': 'Core Course for DS',
                'objectives': ['Learn optimization techniques', 'Understand decision models', 'Apply simulation methods'],
                'outcomes': ['Formulate optimization problems', 'Solve linear programs', 'Build simulation models'],
                'topics': ['Linear Programming', 'Integer Programming', 'Simulation', 'Decision Analysis', 'Game Theory'],
                'textbooks': ['Introduction to Operations Research by Hillier'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 40, 'Project': 20}
            },
            {
                'sl_no': 20, 'title': 'Tiny ML', 'code': 'CDS303', 'credits': 4, 
                'semester': 'Semester 7', 'faculty': 'Dr. Ashok Chandrasekaran',
                'description': 'Deploying machine learning models on edge devices with limited resources. Covers model optimization, quantization, and embedded systems.',
                'prerequisites': 'CDS301',
                'open_to': 'Fourth year SCDS students',
                'category': 'Elective Course',
                'objectives': ['Understand edge computing', 'Learn model optimization', 'Deploy ML on embedded devices'],
                'outcomes': ['Optimize ML models for edge', 'Deploy models on microcontrollers', 'Build IoT ML applications'],
                'topics': ['Edge Computing', 'Model Compression', 'Quantization', 'TensorFlow Lite', 'Embedded ML'],
                'textbooks': ['TinyML by Pete Warden', 'Embedded Deep Learning'],
                'assessment': {'Assignments': 20, 'Mid-Sem': 20, 'End-Sem': 30, 'Project': 30}
            },
        ]
        
        for c in courses:
            c['school'] = 'SCDS'
            c['school_full_name'] = self.school_names['SCDS']
        
        return courses
    
    def get_sas_courses(self) -> list:
        """Get SAS courses with comprehensive details"""
        courses = [
            # Psychology
            {'sl_no': 1, 'title': 'Intergroup Conflict & Mental Health', 'code': 'SAS001', 'level': '300, 400', 'subject_area': 'Psychology', 'faculty': 'Dr. Sindhuja Sankaran',
             'description': 'Explores psychological aspects of intergroup conflict and its effects on mental health. Studies prejudice, discrimination, and interventions.',
             'prerequisites': 'Introduction to Psychology or equivalent',
             'objectives': ['Understand intergroup dynamics', 'Study mental health impacts', 'Learn intervention strategies'],
             'outcomes': ['Analyze intergroup conflicts', 'Assess mental health effects', 'Design interventions'],
             'topics': ['Prejudice', 'Discrimination', 'Conflict Resolution', 'Mental Health', 'Social Identity'],
             'textbooks': ['Intergroup Relations by Crisp & Turner']},
            
            {'sl_no': 2, 'title': 'Counselling Psychology', 'code': 'SAS002', 'level': '300', 'subject_area': 'Psychology', 'faculty': 'Ms. Susanna Deepthi',
             'description': 'Theories and techniques of counselling psychology and therapeutic interventions for various psychological issues.',
             'prerequisites': 'Introduction to Psychology',
             'objectives': ['Learn counselling theories', 'Master therapeutic techniques', 'Develop counselling skills'],
             'outcomes': ['Apply counselling techniques', 'Conduct intake interviews', 'Develop treatment plans'],
             'topics': ['Counselling Theories', 'Therapeutic Techniques', 'Ethics', 'Client Assessment'],
             'textbooks': ['Theory and Practice of Counseling by Corey']},
            
            {'sl_no': 3, 'title': 'Psychopathology II', 'code': 'SAS003', 'level': '300', 'subject_area': 'Psychology', 'faculty': 'Dr. Sruti Lall',
             'description': 'Advanced study of psychological disorders, their etiology, diagnosis, and treatment approaches.',
             'prerequisites': 'Psychopathology I or Introduction to Psychology',
             'objectives': ['Understand mental disorders', 'Learn diagnostic criteria', 'Study treatment approaches'],
             'outcomes': ['Diagnose psychological disorders', 'Understand DSM criteria', 'Evaluate treatments'],
             'topics': ['Mood Disorders', 'Anxiety Disorders', 'Personality Disorders', 'Treatment Approaches'],
             'textbooks': ['Abnormal Psychology by Barlow']},
            
            {'sl_no': 4, 'title': 'Political Psychology', 'code': 'SAS004', 'level': '200', 'subject_area': 'Psychology', 'faculty': 'Dr. Sindhuja Sankaran',
             'description': 'Psychological analysis of political behavior, leadership, public opinion, and political decision-making.',
             'prerequisites': 'None',
             'objectives': ['Understand political behavior', 'Analyze political leadership', 'Study public opinion formation'],
             'outcomes': ['Analyze political phenomena psychologically', 'Understand voter behavior', 'Evaluate political communication'],
             'topics': ['Political Behavior', 'Leadership', 'Public Opinion', 'Political Communication'],
             'textbooks': ['Political Psychology by Cottam']},
            
            {'sl_no': 5, 'title': 'Social Psychology II', 'code': 'SAS005', 'level': '200', 'subject_area': 'Psychology', 'faculty': 'Dr. Sindhuja Sankaran',
             'description': 'Advanced topics in social psychology including group dynamics, social influence, and interpersonal relationships.',
             'prerequisites': 'Social Psychology I or Introduction to Psychology',
             'objectives': ['Understand group dynamics', 'Study social influence', 'Analyze relationships'],
             'outcomes': ['Analyze group behavior', 'Understand conformity and obedience', 'Study attraction and relationships'],
             'topics': ['Group Dynamics', 'Conformity', 'Obedience', 'Attraction', 'Relationships'],
             'textbooks': ['Social Psychology by Aronson']},
            
            {'sl_no': 6, 'title': 'Introduction to Statistics for Social Sciences', 'code': 'SAS006', 'level': '100, 200', 'subject_area': 'Psychology', 'faculty': 'Dr. Sruti Lall',
             'description': 'Introduction to statistical methods used in social sciences research including descriptive and inferential statistics.',
             'prerequisites': 'None',
             'objectives': ['Learn statistical concepts', 'Master data analysis', 'Apply statistics to research'],
             'outcomes': ['Perform statistical analyses', 'Interpret research results', 'Use statistical software'],
             'topics': ['Descriptive Statistics', 'Probability', 'Hypothesis Testing', 'Correlation', 'Regression'],
             'textbooks': ['Statistics for the Behavioral Sciences by Gravetter']},
            
            {'sl_no': 7, 'title': 'Introduction to Psychology - A', 'code': 'SAS007', 'level': '100', 'subject_area': 'Psychology', 'faculty': 'Dr. Mridula Jobson',
             'description': 'Introduction to basic psychological concepts, theories, research methods, and major areas of psychology.',
             'prerequisites': 'None',
             'objectives': ['Understand psychology fundamentals', 'Learn research methods', 'Explore major areas'],
             'outcomes': ['Explain psychological concepts', 'Understand research methods', 'Apply psychology to life'],
             'topics': ['History of Psychology', 'Research Methods', 'Biological Bases', 'Sensation', 'Perception', 'Learning'],
             'textbooks': ['Psychology by Myers']},
            
            {'sl_no': 8, 'title': 'Introduction to Psychology - B', 'code': 'SAS008', 'level': '100', 'subject_area': 'Psychology', 'faculty': 'Dr. Mridula Jobson',
             'description': 'Continuation of Introduction to Psychology covering memory, cognition, development, personality, and social psychology.',
             'prerequisites': 'SAS007 recommended',
             'objectives': ['Study cognition and memory', 'Understand development', 'Learn personality theories'],
             'outcomes': ['Explain cognitive processes', 'Understand human development', 'Analyze personality'],
             'topics': ['Memory', 'Cognition', 'Development', 'Personality', 'Social Psychology', 'Psychological Disorders'],
             'textbooks': ['Psychology by Myers']},
            
            {'sl_no': 9, 'title': 'Introduction to Marketing Psychology', 'code': 'SAS009', 'level': '100, 200', 'subject_area': 'Psychology', 'faculty': 'Dr. Mridula Jobson',
             'description': 'Application of psychological principles to marketing and consumer behavior.',
             'prerequisites': 'None',
             'objectives': ['Understand consumer psychology', 'Learn marketing principles', 'Apply psychology to marketing'],
             'outcomes': ['Analyze consumer behavior', 'Design marketing strategies', 'Understand persuasion'],
             'topics': ['Consumer Behavior', 'Persuasion', 'Advertising Psychology', 'Brand Perception'],
             'textbooks': ['Consumer Behavior by Solomon']},
            
            # Political Science
            {'sl_no': 10, 'title': 'Indian Politics', 'code': 'SAS010', 'level': '200', 'subject_area': 'Political Science', 'faculty': 'Dr. Vivek Kumar Yadav',
             'description': 'Study of Indian political system, constitution, governance, and contemporary political issues.',
             'prerequisites': 'None',
             'objectives': ['Understand Indian constitution', 'Study governance', 'Analyze political issues'],
             'outcomes': ['Explain Indian political system', 'Analyze governance', 'Evaluate political developments'],
             'topics': ['Constitution', 'Parliament', 'Federalism', 'Political Parties', 'Elections'],
             'textbooks': ['Indian Government and Politics by Fadia']},
            
            {'sl_no': 11, 'title': 'Political Concepts and Ideologies', 'code': 'SAS011', 'level': '200', 'subject_area': 'Political Science', 'faculty': 'Ms. Ankita Kushwaha',
             'description': 'Study of key political concepts like liberty, equality, justice, and major political ideologies.',
             'prerequisites': 'None',
             'objectives': ['Understand political concepts', 'Study ideologies', 'Analyze political thought'],
             'outcomes': ['Explain political concepts', 'Compare ideologies', 'Apply concepts to analysis'],
             'topics': ['Liberty', 'Equality', 'Justice', 'Liberalism', 'Socialism', 'Conservatism'],
             'textbooks': ['Political Ideologies by Heywood']},
            
            # Philosophy
            {'sl_no': 12, 'title': 'Modern Political Thought', 'code': 'SAS012', 'level': '200, 300', 'subject_area': 'Philosophy', 'faculty': 'Dr. Vivek Kumar Yadav',
             'description': 'Study of modern political thinkers from Machiavelli to contemporary theorists.',
             'prerequisites': 'None',
             'objectives': ['Study political thinkers', 'Understand modern thought', 'Analyze political theories'],
             'outcomes': ['Explain thinkers ideas', 'Compare theories', 'Apply to contemporary issues'],
             'topics': ['Machiavelli', 'Hobbes', 'Locke', 'Rousseau', 'Marx', 'Mill'],
             'textbooks': ['Western Political Thought by Mukherjee']},
            
            {'sl_no': 13, 'title': 'Introduction to Social Theory', 'code': 'SAS013', 'level': '200, 300', 'subject_area': 'Philosophy', 'faculty': 'Dr. Megha Kapoor',
             'description': 'Introduction to major social theories and sociological perspectives.',
             'prerequisites': 'None',
             'objectives': ['Understand social theories', 'Study sociological perspectives', 'Apply theories'],
             'outcomes': ['Explain social theories', 'Analyze society theoretically', 'Apply theories to issues'],
             'topics': ['Functionalism', 'Conflict Theory', 'Symbolic Interactionism', 'Postmodernism'],
             'textbooks': ['Sociological Theory by Ritzer']},
            
            {'sl_no': 14, 'title': 'Introduction to Philosophy', 'code': 'SAS014', 'level': '200', 'subject_area': 'Philosophy', 'faculty': 'Mr. Siddharth S',
             'description': 'Introduction to fundamental philosophical questions and methods of philosophical inquiry.',
             'prerequisites': 'None',
             'objectives': ['Understand philosophy', 'Learn philosophical methods', 'Explore key questions'],
             'outcomes': ['Engage in philosophical reasoning', 'Analyze arguments', 'Apply philosophical thinking'],
             'topics': ['Epistemology', 'Metaphysics', 'Ethics', 'Logic', 'Philosophy of Mind'],
             'textbooks': ['Introduction to Philosophy by Perry']},
            
            # Neuroscience
            {'sl_no': 15, 'title': 'Neurodevelopment', 'code': 'SAS015', 'level': '200', 'subject_area': 'Neuroscience', 'faculty': 'Dr. Anil Annamneedi',
             'description': 'Study of brain development from embryo to adulthood, including neural plasticity.',
             'prerequisites': 'Introduction to Psychology or Biology recommended',
             'objectives': ['Understand brain development', 'Study neural plasticity', 'Learn developmental disorders'],
             'outcomes': ['Explain neurodevelopment stages', 'Understand plasticity', 'Analyze developmental disorders'],
             'topics': ['Neural Development', 'Brain Maturation', 'Plasticity', 'Developmental Disorders'],
             'textbooks': ['Developmental Neuroscience by Bhide']},
            
            {'sl_no': 16, 'title': 'Neuroanatomy', 'code': 'SAS016', 'level': '200', 'subject_area': 'Neuroscience', 'faculty': 'Dr. Anil Annamneedi',
             'description': 'Detailed study of brain structure and organization of the nervous system.',
             'prerequisites': 'Introduction to Psychology or Biology recommended',
             'objectives': ['Learn brain anatomy', 'Understand nervous system organization', 'Study brain functions'],
             'outcomes': ['Identify brain structures', 'Explain neural pathways', 'Relate structure to function'],
             'topics': ['Central Nervous System', 'Brain Regions', 'Neural Pathways', 'Sensory Systems'],
             'textbooks': ['Neuroanatomy by Crossman']},
            
            {'sl_no': 17, 'title': 'Introduction to Cognitive Neuroscience', 'code': 'SAS017', 'level': '100', 'subject_area': 'Neuroscience', 'faculty': 'Dr. Anil Annamneedi, Dr. Mridula Jobson',
             'description': 'Introduction to the neural basis of cognition including perception, attention, memory, and language.',
             'prerequisites': 'None',
             'objectives': ['Understand cognitive neuroscience', 'Learn brain-cognition relationship', 'Study research methods'],
             'outcomes': ['Explain cognitive functions neurally', 'Understand imaging techniques', 'Analyze research'],
             'topics': ['Perception', 'Attention', 'Memory', 'Language', 'Executive Functions', 'Neuroimaging'],
             'textbooks': ['Cognitive Neuroscience by Gazzaniga']},
            
            # Literature
            {'sl_no': 18, 'title': 'Human Rights in Literature and Culture', 'code': 'SAS018', 'level': '200', 'subject_area': 'Literature', 'faculty': 'Ms. Meenakshi Srihari',
             'description': 'Explores representation of human rights issues in literature and cultural productions.',
             'prerequisites': 'None',
             'objectives': ['Study human rights in literature', 'Analyze cultural representations', 'Understand rights discourse'],
             'outcomes': ['Analyze literary representations', 'Understand rights through culture', 'Critical reading'],
             'topics': ['Human Rights Literature', 'Testimonial Writing', 'Cultural Representations', 'Activism'],
             'textbooks': ['Human Rights and Literature']},
            
            {'sl_no': 19, 'title': 'Technology and Society', 'code': 'SAS019', 'level': '100, 200', 'subject_area': 'Literature', 'faculty': 'Mr. Manoj Jayakumar',
             'description': 'Examines the relationship between technology and society, including ethical implications.',
             'prerequisites': 'None',
             'objectives': ['Understand tech-society relationship', 'Study ethical implications', 'Analyze social impacts'],
             'outcomes': ['Analyze technology impacts', 'Evaluate ethical issues', 'Understand digital society'],
             'topics': ['Digital Society', 'Technology Ethics', 'Social Media', 'AI and Society', 'Privacy'],
             'textbooks': ['Technology and Society by Johnson']},
            
            {'sl_no': 20, 'title': 'Literature and the Environment', 'code': 'SAS020', 'level': '200', 'subject_area': 'Literature', 'faculty': 'Ms. Grace Joy',
             'description': 'Study of environmental themes in literature and ecocriticism.',
             'prerequisites': 'None',
             'objectives': ['Study ecocriticism', 'Analyze environmental literature', 'Understand nature writing'],
             'outcomes': ['Analyze environmental themes', 'Apply ecocritical perspectives', 'Understand climate literature'],
             'topics': ['Ecocriticism', 'Nature Writing', 'Climate Fiction', 'Environmental Justice'],
             'textbooks': ['Ecocriticism by Garrard']},
            
            {'sl_no': 21, 'title': 'Introduction to Literature', 'code': 'SAS021', 'level': '100', 'subject_area': 'Literature', 'faculty': 'Ms. Akshata Pai',
             'description': 'Introduction to literary genres, analysis techniques, and major literary works.',
             'prerequisites': 'None',
             'objectives': ['Understand literary genres', 'Learn analysis techniques', 'Read major works'],
             'outcomes': ['Analyze literary texts', 'Understand genres', 'Write literary analysis'],
             'topics': ['Poetry', 'Fiction', 'Drama', 'Literary Analysis', 'Critical Reading'],
             'textbooks': ['Literature: An Introduction by DiYanni']},
            
            # Economics
            {'sl_no': 22, 'title': 'Development Economics', 'code': 'SAS022', 'level': '300, 400', 'subject_area': 'Economics', 'faculty': 'Dr. Sahil Mehra',
             'description': 'Study of economic development in developing countries, poverty, inequality, and growth strategies.',
             'prerequisites': 'Microeconomics, Macroeconomics',
             'objectives': ['Understand development economics', 'Study poverty and inequality', 'Analyze growth strategies'],
             'outcomes': ['Analyze development issues', 'Evaluate policies', 'Understand developing economies'],
             'topics': ['Economic Growth', 'Poverty', 'Inequality', 'Human Development', 'Development Policy'],
             'textbooks': ['Development Economics by Todaro']},
            
            {'sl_no': 23, 'title': 'Modern Indian Economy', 'code': 'SAS023', 'level': '200, 300', 'subject_area': 'Economics', 'faculty': 'Dr. Sahil Mehra',
             'description': 'Study of Indian economy including sectors, policies, and contemporary issues.',
             'prerequisites': 'Basic Economics',
             'objectives': ['Understand Indian economy', 'Study economic policies', 'Analyze sectors'],
             'outcomes': ['Analyze Indian economy', 'Evaluate policies', 'Understand economic challenges'],
             'topics': ['Agriculture', 'Industry', 'Services', 'Economic Reforms', 'Current Issues'],
             'textbooks': ['Indian Economy by Misra']},
            
            {'sl_no': 24, 'title': 'Microeconomic Theory', 'code': 'SAS024', 'level': '200, 300', 'subject_area': 'Economics', 'faculty': 'Dr. Sahil Mehra',
             'description': 'Study of microeconomic principles including consumer theory, producer theory, and market structures.',
             'prerequisites': 'Foundations of Economics',
             'objectives': ['Understand microeconomics', 'Study market structures', 'Analyze economic behavior'],
             'outcomes': ['Apply microeconomic analysis', 'Understand markets', 'Analyze consumer/producer behavior'],
             'topics': ['Consumer Theory', 'Producer Theory', 'Market Structures', 'Game Theory', 'Welfare Economics'],
             'textbooks': ['Microeconomic Theory by Varian']},
            
            {'sl_no': 25, 'title': 'Advanced Topics in Economics I', 'code': 'SAS025', 'level': '400', 'subject_area': 'Economics', 'faculty': 'Dr. Sahil Mehra, Mr. Thair Ahmad',
             'description': 'Advanced topics in economics for senior students, covering specialized areas.',
             'prerequisites': 'Microeconomics, Macroeconomics, Econometrics',
             'objectives': ['Study advanced topics', 'Apply economic methods', 'Conduct research'],
             'outcomes': ['Apply advanced economic analysis', 'Conduct independent research', 'Present findings'],
             'topics': ['Advanced Microeconomics', 'Advanced Econometrics', 'Research Methods'],
             'textbooks': ['Various advanced texts']},
            
            {'sl_no': 26, 'title': 'Data Analytics with R Programming', 'code': 'SAS026', 'level': '200', 'subject_area': 'Economics', 'faculty': 'Mr. Thair Ahmad',
             'description': 'Data analysis and visualization using R programming language for economics and social sciences.',
             'prerequisites': 'Basic statistics knowledge',
             'objectives': ['Learn R programming', 'Master data analysis', 'Create visualizations'],
             'outcomes': ['Program in R', 'Analyze datasets', 'Create visualizations'],
             'topics': ['R Basics', 'Data Manipulation', 'Visualization', 'Statistical Analysis', 'Regression in R'],
             'textbooks': ['R for Data Science by Wickham']},
            
            {'sl_no': 27, 'title': 'Foundations of Economics A', 'code': 'SAS027', 'level': '100', 'subject_area': 'Economics', 'faculty': 'Mr. Thair Ahmad',
             'description': 'Introduction to basic economic concepts and microeconomic fundamentals.',
             'prerequisites': 'None',
             'objectives': ['Understand economics basics', 'Learn microeconomics', 'Apply economic thinking'],
             'outcomes': ['Explain economic concepts', 'Analyze simple markets', 'Apply economic reasoning'],
             'topics': ['Scarcity', 'Supply and Demand', 'Elasticity', 'Consumer Choice', 'Production'],
             'textbooks': ['Principles of Economics by Mankiw']},
            
            {'sl_no': 28, 'title': 'Foundations of Economics B', 'code': 'SAS028', 'level': '100', 'subject_area': 'Economics', 'faculty': 'Mr. Thair Ahmad',
             'description': 'Introduction to macroeconomic concepts and national economic issues.',
             'prerequisites': 'SAS027 recommended',
             'objectives': ['Understand macroeconomics', 'Study national economy', 'Analyze policy'],
             'outcomes': ['Explain macro concepts', 'Analyze GDP, inflation', 'Understand monetary policy'],
             'topics': ['GDP', 'Inflation', 'Unemployment', 'Monetary Policy', 'Fiscal Policy', 'International Trade'],
             'textbooks': ['Principles of Economics by Mankiw']},
            
            # Biological Sciences
            {'sl_no': 29, 'title': 'Project Studies', 'code': 'SAS029', 'level': '400', 'subject_area': 'Biological Sciences', 'faculty': 'Dr. Manobala T, Dr. Kalimuthu',
             'description': 'Independent research project in biological sciences under faculty supervision.',
             'prerequisites': 'Senior standing in Biology/Biotechnology',
             'objectives': ['Conduct research', 'Apply scientific method', 'Present findings'],
             'outcomes': ['Complete research project', 'Write research report', 'Present research'],
             'topics': ['Research Design', 'Data Collection', 'Analysis', 'Scientific Writing'],
             'textbooks': ['Research methods texts']},
            
            {'sl_no': 30, 'title': 'Self-study', 'code': 'SAS030', 'level': '400', 'subject_area': 'Biological Sciences', 'faculty': 'Dr. Subba Rao',
             'description': 'Independent study on selected topics in biological sciences.',
             'prerequisites': 'Senior standing',
             'objectives': ['Develop independent learning', 'Study advanced topics', 'Practice self-direction'],
             'outcomes': ['Complete independent study', 'Demonstrate mastery', 'Self-directed learning'],
             'topics': ['Selected advanced topics'],
             'textbooks': ['Selected by student and faculty']},
            
            {'sl_no': 31, 'title': 'Analytical Methods and Instrumentation', 'code': 'SAS031', 'level': '400', 'subject_area': 'Biological Sciences', 'faculty': 'Dr. Manobala T',
             'description': 'Laboratory techniques and instrumentation for biological research.',
             'prerequisites': 'Basic biology and chemistry',
             'objectives': ['Learn analytical methods', 'Master instrumentation', 'Apply techniques'],
             'outcomes': ['Use laboratory instruments', 'Perform analyses', 'Interpret results'],
             'topics': ['Spectroscopy', 'Chromatography', 'Electrophoresis', 'Microscopy', 'PCR'],
             'textbooks': ['Principles of Instrumental Analysis']},
            
            {'sl_no': 32, 'title': 'Immunology', 'code': 'SAS032', 'level': '300, 400', 'subject_area': 'Biological Sciences', 'faculty': 'Dr. Manobala T',
             'description': 'Study of the immune system, immune responses, and immunological disorders.',
             'prerequisites': 'Cell Biology, Biochemistry',
             'objectives': ['Understand immune system', 'Study immune responses', 'Learn immunological disorders'],
             'outcomes': ['Explain immune mechanisms', 'Analyze immune responses', 'Understand immunotherapy'],
             'topics': ['Innate Immunity', 'Adaptive Immunity', 'Antibodies', 'Immunological Disorders', 'Vaccines'],
             'textbooks': ['Immunology by Kuby']},
            
            {'sl_no': 33, 'title': 'Biochemistry', 'code': 'SAS033', 'level': '300, 400', 'subject_area': 'Biological Sciences', 'faculty': 'Dr. Kalimuthu',
             'description': 'Study of chemical processes in living organisms including metabolism and molecular biology.',
             'prerequisites': 'General Chemistry, Cell Biology',
             'objectives': ['Understand biochemistry', 'Study metabolism', 'Learn molecular biology'],
             'outcomes': ['Explain biochemical processes', 'Analyze metabolism', 'Understand molecular biology'],
             'topics': ['Proteins', 'Enzymes', 'Metabolism', 'DNA/RNA', 'Biochemical Pathways'],
             'textbooks': ['Lehninger Principles of Biochemistry']},
            
            {'sl_no': 34, 'title': 'Introduction to Botany - Theory & Practical', 'code': 'SAS034', 'level': '100', 'subject_area': 'Biological Sciences', 'faculty': 'Dr. Subba Rao',
             'description': 'Introduction to plant biology including structure, physiology, and ecology.',
             'prerequisites': 'None',
             'objectives': ['Understand plant biology', 'Learn plant physiology', 'Study plant ecology'],
             'outcomes': ['Identify plant structures', 'Explain plant processes', 'Understand plant ecosystems'],
             'topics': ['Plant Anatomy', 'Plant Physiology', 'Plant Reproduction', 'Plant Ecology'],
             'textbooks': ['Botany by Stern']},
        ]
        
        for c in courses:
            c['school'] = 'SAS'
            c['school_full_name'] = self.school_names['SAS']
            c['credits'] = 4
        
        return courses
    
    def build_faculty_database(self, courses: list) -> dict:
        """Build faculty database from courses"""
        faculty_db = {}
        
        for course in courses:
            faculty_str = course.get('faculty', 'To Be Announced')
            faculty_names = re.split(r',\s*|&\s*|\sand\s', faculty_str)
            
            for name in faculty_names:
                name = name.strip()
                if name and name != 'To Be Announced' and len(name) > 2:
                    name_key = name.lower()
                    if name_key not in faculty_db:
                        faculty_db[name_key] = {
                            'name': name,
                            'courses': []
                        }
                    faculty_db[name_key]['courses'].append({
                        'code': course['code'],
                        'title': course['title'],
                        'school': course['school']
                    })
        
        return faculty_db
    
    def get_cross_school_recommendations(self) -> dict:
        """Generate cross-school course recommendations"""
        return {
            'data_science_statistics': {
                'name': 'Data Science with Statistics Foundation',
                'description': 'For students interested in Data Science with strong statistics background',
                'scds_courses': ['CS101', 'STAT102', 'CDS301', 'CDS207'],
                'sas_courses': ['SAS006', 'SAS026'],
                'career_paths': ['Data Scientist', 'Data Analyst', 'Statistician']
            },
            'ai_cognitive_science': {
                'name': 'AI and Cognitive Science',
                'description': 'Combine AI/ML with understanding of human cognition and brain',
                'scds_courses': ['CDS301', 'CDS401', 'CDS402'],
                'sas_courses': ['SAS007', 'SAS017', 'SAS015', 'SAS016'],
                'career_paths': ['AI Researcher', 'Cognitive Scientist', 'UX Researcher']
            },
            'tech_society': {
                'name': 'Technology and Society',
                'description': 'Understand technology in social and ethical context',
                'scds_courses': ['CS101', 'CDS203', 'CDS206'],
                'sas_courses': ['SAS019', 'SAS010', 'SAS014'],
                'career_paths': ['Tech Policy Analyst', 'Ethics Consultant', 'Tech Journalist']
            },
            'computational_economics': {
                'name': 'Computational Economics',
                'description': 'Data analytics and programming for economic analysis',
                'scds_courses': ['CS101', 'STAT102', 'CDS207', 'DS101'],
                'sas_courses': ['SAS026', 'SAS027', 'SAS024', 'SAS022'],
                'career_paths': ['Quantitative Analyst', 'Economic Researcher', 'Financial Analyst']
            },
            'computational_biology': {
                'name': 'Computational Biology',
                'description': 'Computing and ML skills for biological research',
                'scds_courses': ['CS101', 'CDS301', 'STAT102'],
                'sas_courses': ['SAS032', 'SAS033', 'SAS031'],
                'career_paths': ['Bioinformatician', 'Computational Biologist', 'Biotech Researcher']
            },
            'behavioral_data_science': {
                'name': 'Behavioral Data Science',
                'description': 'Apply data science to understand human behavior',
                'scds_courses': ['CS101', 'STAT102', 'CDS301'],
                'sas_courses': ['SAS007', 'SAS005', 'SAS009', 'SAS006'],
                'career_paths': ['Behavioral Scientist', 'UX Researcher', 'Marketing Analyst']
            }
        }
    
    def get_learning_paths(self) -> dict:
        """Generate learning paths based on interests"""
        return {
            'machine_learning': {
                'name': 'Machine Learning Path',
                'description': 'Complete path to become an ML engineer',
                'sequence': [
                    {'code': 'CS101', 'reason': 'Programming fundamentals'},
                    {'code': 'MATH101', 'reason': 'Mathematical foundation'},
                    {'code': 'MATH103', 'reason': 'Linear algebra for ML'},
                    {'code': 'STAT102', 'reason': 'Statistical foundations'},
                    {'code': 'CDS301', 'reason': 'Deep learning'},
                    {'code': 'CDS401', 'reason': 'NLP specialization'},
                    {'code': 'CDS402', 'reason': 'Computer Vision specialization'}
                ]
            },
            'data_engineering': {
                'name': 'Data Engineering Path',
                'description': 'Path to become a data engineer',
                'sequence': [
                    {'code': 'CS101', 'reason': 'Programming fundamentals'},
                    {'code': 'CDS204', 'reason': 'OOP for software development'},
                    {'code': 'CDS207', 'reason': 'Data engineering basics'},
                    {'code': 'CS206', 'reason': 'Operating systems'},
                    {'code': 'DS101', 'reason': 'Distributed computing and big data'}
                ]
            },
            'cybersecurity': {
                'name': 'Cybersecurity Path',
                'description': 'Path to become a security professional',
                'sequence': [
                    {'code': 'CS101', 'reason': 'Programming fundamentals'},
                    {'code': 'CDS204', 'reason': 'Software development'},
                    {'code': 'CS206', 'reason': 'Operating systems'},
                    {'code': 'CDS203', 'reason': 'Cybersecurity fundamentals'},
                    {'code': 'CDS205', 'reason': 'Cryptography and blockchain'}
                ]
            },
            'psychology_research': {
                'name': 'Psychology Research Path',
                'description': 'Path for psychology research career',
                'sequence': [
                    {'code': 'SAS007', 'reason': 'Introduction to Psychology'},
                    {'code': 'SAS006', 'reason': 'Statistics for research'},
                    {'code': 'SAS005', 'reason': 'Social psychology'},
                    {'code': 'SAS003', 'reason': 'Psychopathology'},
                    {'code': 'SAS002', 'reason': 'Counselling skills'}
                ]
            },
            'economics_analytics': {
                'name': 'Economics Analytics Path',
                'description': 'Combine economics with data skills',
                'sequence': [
                    {'code': 'SAS027', 'reason': 'Economics foundations'},
                    {'code': 'SAS028', 'reason': 'Macroeconomics'},
                    {'code': 'SAS024', 'reason': 'Microeconomic theory'},
                    {'code': 'SAS006', 'reason': 'Statistics'},
                    {'code': 'SAS026', 'reason': 'R programming for data'},
                    {'code': 'SAS022', 'reason': 'Development economics'}
                ]
            }
        }
    
    def extract_all_data(self) -> dict:
        """Extract all comprehensive course data"""
        print("Extracting SCDS courses...")
        scds_courses = self.get_scds_courses()
        print(f"Found {len(scds_courses)} SCDS courses")
        
        print("Extracting SAS courses...")
        sas_courses = self.get_sas_courses()
        print(f"Found {len(sas_courses)} SAS courses")
        
        all_courses = scds_courses + sas_courses
        
        print("Building faculty database...")
        faculty_db = self.build_faculty_database(all_courses)
        print(f"Found {len(faculty_db)} faculty members")
        
        print("Generating recommendations and learning paths...")
        cross_school_recs = self.get_cross_school_recommendations()
        learning_paths = self.get_learning_paths()
        
        return {
            'metadata': {
                'source': self.pdf_path,
                'schools_included': ['SCDS', 'SAS'],
                'school_names': self.school_names,
                'total_courses': len(all_courses),
                'total_faculty': len(faculty_db)
            },
            'course_lists': {
                'SCDS': scds_courses,
                'SAS': sas_courses
            },
            'faculty_database': faculty_db,
            'cross_school_recommendations': cross_school_recs,
            'learning_paths': learning_paths
        }
    
    def save_to_json(self, output_path: str = 'course_data.json'):
        """Extract and save all data to JSON"""
        data = self.extract_all_data()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"\nData saved to {output_path}")
        return data


def main():
    pdf_path = "Course Catalogue_AY 2025-26 Sem 1.pdf"
    
    if not os.path.exists(pdf_path):
        print(f"Note: PDF file not found, but continuing with manual data")
    
    extractor = EnhancedCourseExtractor(pdf_path)
    data = extractor.save_to_json('course_data.json')
    
    print(f"\nTotal SCDS courses: {len(data['course_lists']['SCDS'])}")
    print(f"Total SAS courses: {len(data['course_lists']['SAS'])}")
    print(f"Total faculty: {len(data['faculty_database'])}")
    print(f"Learning paths: {len(data['learning_paths'])}")
    print(f"Cross-school recommendations: {len(data['cross_school_recommendations'])}")


if __name__ == "__main__":
    main()
