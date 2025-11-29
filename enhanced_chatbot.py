"""
Enhanced Course Catalog Chatbot with:
1. More Course Details (outcomes, syllabus, assessment, textbooks)
2. Smart Recommendations (learning paths, next courses, no-prereq courses)
5. Comparison Feature (compare courses side-by-side)
"""

import json
import re
import os
import pickle
from difflib import SequenceMatcher
from typing import Optional
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class EnhancedChatbot:
    """Enhanced Course Catalog Chatbot"""
    
    def __init__(self, data_path: str = 'course_data.json'):
        with open(data_path, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
        
        self.scds_courses = self.data['course_lists']['SCDS']
        self.sas_courses = self.data['course_lists']['SAS']
        self.all_courses = self.scds_courses + self.sas_courses
        self.faculty_database = self.data['faculty_database']
        self.cross_school_recs = self.data.get('cross_school_recommendations', {})
        self.learning_paths = self.data.get('learning_paths', {})
        
        # Build course index by code
        self.course_by_code = {c['code']: c for c in self.all_courses}
        
        # Initialize semantic search
        self._init_semantic_search()
    
    def _init_semantic_search(self):
        """Initialize semantic search model and embeddings"""
        index_path = 'enhanced_chatbot_index.pkl'
        
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
        if os.path.exists(index_path):
            try:
                with open(index_path, 'rb') as f:
                    cached = pickle.load(f)
                    if len(cached['embeddings']) == len(self.all_courses):
                        self.course_embeddings = cached['embeddings']
                        self.search_texts = cached['texts']
                        return
            except:
                pass
        
        # Create rich text for each course
        self.search_texts = []
        for c in self.all_courses:
            topics = ', '.join(c.get('topics', []))
            outcomes = ' '.join(c.get('outcomes', []))
            text = f"{c['title']} {c['code']} {c.get('description', '')} {c['school']} {topics} {outcomes} {c.get('faculty', '')}"
            self.search_texts.append(text)
        
        self.course_embeddings = self.model.encode(self.search_texts)
        
        with open(index_path, 'wb') as f:
            pickle.dump({
                'embeddings': self.course_embeddings,
                'texts': self.search_texts
            }, f)
    
    def semantic_search(self, query: str, top_k: int = 5) -> list:
        """Search courses using semantic similarity"""
        query_embedding = self.model.encode([query])
        similarities = cosine_similarity(query_embedding, self.course_embeddings)[0]
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0.2:
                results.append({
                    'course': self.all_courses[idx],
                    'score': float(similarities[idx])
                })
        return results
    
    def get_course_by_code(self, code: str) -> Optional[dict]:
        """Get course by code (case-insensitive)"""
        code_upper = code.upper()
        return self.course_by_code.get(code_upper)
    
    def format_course_details(self, course: dict, detail_level: str = 'full') -> str:
        """Format course with comprehensive details"""
        lines = []
        lines.append(f"📚 **{course['title']}** ({course['code']})")
        lines.append(f"🏫 School: {course.get('school_full_name', course['school'])}")
        lines.append(f"📊 Credits: {course.get('credits', 4)}")
        
        if 'semester' in course:
            lines.append(f"📅 Semester: {course['semester']}")
        if 'level' in course:
            lines.append(f"📈 Level: {course['level']}")
        if 'category' in course:
            lines.append(f"🏷️ Category: {course['category']}")
        if 'faculty' in course:
            lines.append(f"👨‍🏫 Faculty: {course['faculty']}")
        
        if course.get('description'):
            lines.append(f"\n**Description:**\n{course['description']}")
        
        if course.get('prerequisites'):
            lines.append(f"\n**Prerequisites:** {course['prerequisites']}")
        
        if detail_level == 'full':
            if course.get('objectives'):
                lines.append("\n**Course Objectives:**")
                for obj in course['objectives']:
                    lines.append(f"  • {obj}")
            
            if course.get('outcomes'):
                lines.append("\n**Learning Outcomes:**")
                for outcome in course['outcomes']:
                    lines.append(f"  ✓ {outcome}")
            
            if course.get('topics'):
                lines.append(f"\n**Topics Covered:** {', '.join(course['topics'])}")
            
            if course.get('textbooks'):
                lines.append("\n**Textbooks/References:**")
                for book in course['textbooks']:
                    lines.append(f"  📖 {book}")
            
            if course.get('assessment'):
                lines.append("\n**Assessment:**")
                for component, weight in course['assessment'].items():
                    lines.append(f"  • {component}: {weight}%")
        
        return '\n'.join(lines)
    
    # ==================== FEATURE 1: Course Details ====================
    
    def get_course_outcomes(self, code: str) -> str:
        """Get learning outcomes for a course"""
        course = self.get_course_by_code(code)
        if not course:
            return f"❌ Course {code} not found."
        
        lines = [f"📚 **Learning Outcomes for {course['title']} ({code})**\n"]
        
        if course.get('outcomes'):
            for i, outcome in enumerate(course['outcomes'], 1):
                lines.append(f"{i}. {outcome}")
        else:
            lines.append("No specific outcomes listed for this course.")
        
        return '\n'.join(lines)
    
    def get_course_syllabus(self, code: str) -> str:
        """Get syllabus/topics for a course"""
        course = self.get_course_by_code(code)
        if not course:
            return f"❌ Course {code} not found."
        
        lines = [f"📋 **Syllabus for {course['title']} ({code})**\n"]
        
        if course.get('topics'):
            lines.append("**Topics Covered:**")
            for i, topic in enumerate(course['topics'], 1):
                lines.append(f"  {i}. {topic}")
        
        if course.get('description'):
            lines.append(f"\n**Course Description:**\n{course['description']}")
        
        return '\n'.join(lines)
    
    def get_course_assessment(self, code: str) -> str:
        """Get assessment pattern for a course"""
        course = self.get_course_by_code(code)
        if not course:
            return f"❌ Course {code} not found."
        
        lines = [f"📝 **Assessment for {course['title']} ({code})**\n"]
        
        if course.get('assessment'):
            total = 0
            for component, weight in course['assessment'].items():
                lines.append(f"• {component}: {weight}%")
                total += weight
            lines.append(f"\n**Total: {total}%**")
        else:
            lines.append("Assessment details not available. Typically includes assignments, mid-sem, and end-sem exams.")
        
        return '\n'.join(lines)
    
    def get_course_textbooks(self, code: str) -> str:
        """Get textbooks/references for a course"""
        course = self.get_course_by_code(code)
        if not course:
            return f"❌ Course {code} not found."
        
        lines = [f"📖 **Textbooks for {course['title']} ({code})**\n"]
        
        if course.get('textbooks'):
            for book in course['textbooks']:
                lines.append(f"  • {book}")
        else:
            lines.append("Textbook information not available.")
        
        return '\n'.join(lines)
    
    # ==================== FEATURE 2: Smart Recommendations ====================
    
    def get_learning_path(self, interest: str) -> str:
        """Get learning path for a given interest"""
        interest_lower = interest.lower()
        
        # Match interest to learning path
        path_match = None
        for key, path in self.learning_paths.items():
            if any(word in interest_lower for word in key.split('_')) or \
               any(word in interest_lower for word in path['name'].lower().split()):
                path_match = path
                break
        
        if not path_match:
            # Try semantic match
            available = list(self.learning_paths.keys())
            return f"❓ I couldn't find a specific learning path for '{interest}'.\n\n**Available paths:**\n" + \
                   '\n'.join([f"  • {self.learning_paths[k]['name']}" for k in available]) + \
                   "\n\nTry asking about: machine learning, data engineering, cybersecurity, psychology, or economics."
        
        lines = [f"🎯 **{path_match['name']}**"]
        lines.append(f"_{path_match['description']}_\n")
        lines.append("**Recommended Course Sequence:**")
        
        for i, step in enumerate(path_match['sequence'], 1):
            course = self.get_course_by_code(step['code'])
            if course:
                lines.append(f"\n**Step {i}: {course['title']}** ({step['code']})")
                lines.append(f"   Why: {step['reason']}")
                if course.get('prerequisites') and course['prerequisites'] != 'None':
                    lines.append(f"   Prerequisites: {course['prerequisites']}")
        
        return '\n'.join(lines)
    
    def get_next_courses(self, code: str) -> str:
        """Suggest what to take after completing a course"""
        current_course = self.get_course_by_code(code)
        if not current_course:
            return f"❌ Course {code} not found."
        
        next_courses = []
        
        for course in self.all_courses:
            prereqs = course.get('prerequisites', '')
            if code in prereqs or current_course['title'].lower() in prereqs.lower():
                next_courses.append(course)
        
        lines = [f"🔜 **After completing {current_course['title']} ({code}), you can take:**\n"]
        
        if next_courses:
            for course in next_courses:
                lines.append(f"• **{course['title']}** ({course['code']}) - {course['school']}")
                if course.get('description'):
                    lines.append(f"  _{course['description'][:100]}..._")
        else:
            # Suggest based on same school and higher level
            lines.append("_No direct follow-up courses found. Here are related courses:_\n")
            results = self.semantic_search(current_course['title'], top_k=5)
            for r in results:
                if r['course']['code'] != code:
                    lines.append(f"• **{r['course']['title']}** ({r['course']['code']})")
        
        return '\n'.join(lines)
    
    def get_no_prereq_courses(self, school: str = None) -> str:
        """Get courses with no prerequisites"""
        no_prereq = []
        
        for course in self.all_courses:
            prereqs = course.get('prerequisites', 'None')
            if prereqs in ['None', 'none', '', None] or 'none' in prereqs.lower():
                if school is None or course['school'].upper() == school.upper():
                    no_prereq.append(course)
        
        school_text = f" in {school}" if school else ""
        lines = [f"🚀 **Courses with No Prerequisites{school_text}:**\n"]
        
        # Group by school
        by_school = {}
        for c in no_prereq:
            s = c['school']
            if s not in by_school:
                by_school[s] = []
            by_school[s].append(c)
        
        for s, courses in by_school.items():
            lines.append(f"\n**{s} ({len(courses)} courses):**")
            for c in courses[:10]:  # Limit to 10 per school
                lines.append(f"  • {c['title']} ({c['code']})")
            if len(courses) > 10:
                lines.append(f"  _...and {len(courses)-10} more_")
        
        lines.append(f"\n_Total: {len(no_prereq)} courses available without prerequisites_")
        return '\n'.join(lines)
    
    def get_beginner_courses(self, field: str = None) -> str:
        """Get beginner/introductory courses"""
        beginner_courses = []
        
        keywords = ['introduction', 'intro', 'foundations', 'fundamentals', 'basics', 'i ']
        
        for course in self.all_courses:
            title_lower = course['title'].lower()
            if any(kw in title_lower for kw in keywords):
                if field is None or field.lower() in title_lower or \
                   field.lower() in course.get('subject_area', '').lower():
                    beginner_courses.append(course)
        
        field_text = f" for {field}" if field else ""
        lines = [f"🌟 **Beginner/Introductory Courses{field_text}:**\n"]
        
        for c in beginner_courses:
            prereqs = c.get('prerequisites', 'None')
            lines.append(f"• **{c['title']}** ({c['code']}) - {c['school']}")
            if prereqs not in ['None', '', None]:
                lines.append(f"  _Prerequisites: {prereqs}_")
        
        if not beginner_courses:
            lines.append("No introductory courses found matching your criteria.")
        
        return '\n'.join(lines)
    
    # ==================== FEATURE 5: Comparison ====================
    
    def compare_courses(self, code1: str, code2: str) -> str:
        """Compare two courses side by side"""
        course1 = self.get_course_by_code(code1)
        course2 = self.get_course_by_code(code2)
        
        if not course1:
            return f"❌ Course {code1} not found."
        if not course2:
            return f"❌ Course {code2} not found."
        
        lines = [f"⚖️ **Comparison: {course1['code']} vs {course2['code']}**\n"]
        lines.append("=" * 60)
        
        # Title
        lines.append(f"\n**📚 Course Title:**")
        lines.append(f"  • {course1['code']}: {course1['title']}")
        lines.append(f"  • {course2['code']}: {course2['title']}")
        
        # School
        lines.append(f"\n**🏫 School:**")
        lines.append(f"  • {course1['code']}: {course1['school']}")
        lines.append(f"  • {course2['code']}: {course2['school']}")
        
        # Credits
        lines.append(f"\n**📊 Credits:**")
        lines.append(f"  • {course1['code']}: {course1.get('credits', 'N/A')}")
        lines.append(f"  • {course2['code']}: {course2.get('credits', 'N/A')}")
        
        # Prerequisites
        lines.append(f"\n**📋 Prerequisites:**")
        lines.append(f"  • {course1['code']}: {course1.get('prerequisites', 'None')}")
        lines.append(f"  • {course2['code']}: {course2.get('prerequisites', 'None')}")
        
        # Faculty
        lines.append(f"\n**👨‍🏫 Faculty:**")
        lines.append(f"  • {course1['code']}: {course1.get('faculty', 'TBA')}")
        lines.append(f"  • {course2['code']}: {course2.get('faculty', 'TBA')}")
        
        # Topics Comparison
        topics1 = set(course1.get('topics', []))
        topics2 = set(course2.get('topics', []))
        common_topics = topics1 & topics2
        unique1 = topics1 - topics2
        unique2 = topics2 - topics1
        
        if topics1 or topics2:
            lines.append(f"\n**📖 Topics:**")
            if common_topics:
                lines.append(f"  **Common Topics:** {', '.join(common_topics)}")
            if unique1:
                lines.append(f"  **Only in {course1['code']}:** {', '.join(unique1)}")
            if unique2:
                lines.append(f"  **Only in {course2['code']}:** {', '.join(unique2)}")
        
        # Assessment Comparison
        if course1.get('assessment') or course2.get('assessment'):
            lines.append(f"\n**📝 Assessment Breakdown:**")
            all_components = set(list(course1.get('assessment', {}).keys()) + 
                                list(course2.get('assessment', {}).keys()))
            
            lines.append(f"  {'Component':<20} {course1['code']:<15} {course2['code']:<15}")
            lines.append(f"  {'-'*50}")
            for comp in all_components:
                w1 = course1.get('assessment', {}).get(comp, '-')
                w2 = course2.get('assessment', {}).get(comp, '-')
                w1_str = f"{w1}%" if w1 != '-' else '-'
                w2_str = f"{w2}%" if w2 != '-' else '-'
                lines.append(f"  {comp:<20} {w1_str:<15} {w2_str:<15}")
        
        # Description
        lines.append(f"\n**📝 Description:**")
        lines.append(f"  **{course1['code']}:** {course1.get('description', 'N/A')[:200]}...")
        lines.append(f"  **{course2['code']}:** {course2.get('description', 'N/A')[:200]}...")
        
        # Recommendation
        lines.append(f"\n**💡 Summary:**")
        if course1['school'] == course2['school']:
            lines.append(f"  Both courses are from {course1['school']}.")
        else:
            lines.append(f"  {course1['code']} is from {course1['school']}, {course2['code']} is from {course2['school']}.")
        
        prereq1 = course1.get('prerequisites', 'None')
        prereq2 = course2.get('prerequisites', 'None')
        if prereq1 in ['None', '', None] and prereq2 not in ['None', '', None]:
            lines.append(f"  {course1['code']} has no prerequisites - easier to start with!")
        elif prereq2 in ['None', '', None] and prereq1 not in ['None', '', None]:
            lines.append(f"  {course2['code']} has no prerequisites - easier to start with!")
        
        return '\n'.join(lines)
    
    # ==================== FACULTY SEARCH ====================
    
    def find_faculty(self, name: str) -> Optional[dict]:
        """Find faculty by name (fuzzy matching)"""
        name_lower = name.lower().strip()
        
        # Remove common words
        name_lower = re.sub(r'\b(dr|mr|ms|prof|professor|sir|madam|teaches|teach|course|courses)\b', '', name_lower).strip()
        name_lower = re.sub(r'\s+', ' ', name_lower).strip()
        
        if not name_lower or len(name_lower) < 2:
            return None
        
        # Direct match
        if name_lower in self.faculty_database:
            return self.faculty_database[name_lower]
        
        # Fuzzy match
        best_match = None
        best_ratio = 0
        
        for key, faculty in self.faculty_database.items():
            # Check if search name is part of faculty name or vice versa
            if name_lower in key or key in name_lower:
                return faculty
            
            # Check individual words
            search_words = name_lower.split()
            faculty_words = key.split()
            
            # Match if all search words are in faculty name
            if all(any(sw in fw for fw in faculty_words) for sw in search_words):
                return faculty
            
            # Sequence matcher for fuzzy matching
            ratio = SequenceMatcher(None, name_lower, key).ratio()
            if ratio > best_ratio and ratio > 0.5:
                best_ratio = ratio
                best_match = faculty
        
        return best_match
    
    def get_faculty_courses(self, name: str) -> str:
        """Get courses taught by a faculty member"""
        faculty = self.find_faculty(name)
        
        if not faculty:
            # Try to find partial matches and suggest
            suggestions = []
            name_lower = name.lower().strip()
            for key, fac in self.faculty_database.items():
                if any(word in key for word in name_lower.split() if len(word) > 2):
                    suggestions.append(fac['name'])
            
            if suggestions:
                lines = [f"❌ Could not find exact match for '{name}'.\n"]
                lines.append("**Did you mean:**")
                for s in suggestions[:5]:
                    lines.append(f"  • {s}")
                return '\n'.join(lines)
            
            return f"❌ Could not find faculty member '{name}'.\n\nTry using their full name like 'Dr. Ram Prasad K' or just 'Ram Prasad'."
        
        lines = [f"👨‍🏫 **Courses taught by {faculty['name']}:**\n"]
        
        for course in faculty['courses']:
            lines.append(f"  • **{course['title']}** ({course['code']}) - {course['school']}")
        
        lines.append(f"\n_Total: {len(faculty['courses'])} course(s)_")
        
        return '\n'.join(lines)
    
    def list_all_faculty(self) -> str:
        """List all faculty members"""
        lines = ["👨‍🏫 **All Faculty Members:**\n"]
        
        # Group by school
        scds_faculty = []
        sas_faculty = []
        
        for key, faculty in self.faculty_database.items():
            schools = set(c['school'] for c in faculty['courses'])
            if 'SCDS' in schools:
                scds_faculty.append(faculty)
            if 'SAS' in schools:
                sas_faculty.append(faculty)
        
        if scds_faculty:
            lines.append("**SCDS Faculty:**")
            for f in sorted(scds_faculty, key=lambda x: x['name']):
                course_count = len([c for c in f['courses'] if c['school'] == 'SCDS'])
                lines.append(f"  • {f['name']} ({course_count} course{'s' if course_count > 1 else ''})")
        
        if sas_faculty:
            lines.append("\n**SAS Faculty:**")
            for f in sorted(sas_faculty, key=lambda x: x['name']):
                course_count = len([c for c in f['courses'] if c['school'] == 'SAS'])
                lines.append(f"  • {f['name']} ({course_count} course{'s' if course_count > 1 else ''})")
        
        lines.append(f"\n_Total: {len(self.faculty_database)} faculty members_")
        
        return '\n'.join(lines)
    
    def list_scds_courses(self) -> str:
        """List all SCDS courses in a structured table format"""
        lines = ["📚 **SCDS Courses (School of Computer & Data Sciences)**\n"]
        lines.append("| # | Code | Course Title | Semester | Faculty |")
        lines.append("|---|------|--------------|----------|---------|")
        
        for i, c in enumerate(self.scds_courses, 1):
            code = c['code']
            title = c['title'][:35] + "..." if len(c['title']) > 35 else c['title']
            semester = c.get('semester', 'N/A')
            faculty = c.get('faculty', 'TBA')
            # Shorten faculty names if too long
            if len(faculty) > 30:
                faculty = faculty.split(',')[0] + " et al."
            lines.append(f"| {i} | {code} | {title} | {semester} | {faculty} |")
        
        lines.append(f"\n_Total: {len(self.scds_courses)} courses_")
        lines.append("\n💡 _Ask about any course code for full details (e.g., 'Tell me about CS101')_")
        
        return '\n'.join(lines)
    
    def list_sas_courses(self) -> str:
        """List all SAS courses grouped by subject area"""
        lines = ["📚 **SAS Courses (School of Arts & Sciences)**\n"]
        
        # Group by subject area
        by_area = {}
        for c in self.sas_courses:
            area = c.get('subject_area', 'General')
            if area not in by_area:
                by_area[area] = []
            by_area[area].append(c)
        
        for area, courses in by_area.items():
            lines.append(f"\n### {area} ({len(courses)} courses)")
            lines.append("| Code | Course Title | Level | Faculty |")
            lines.append("|------|--------------|-------|---------|")
            
            for c in courses:
                code = c['code']
                title = c['title'][:30] + "..." if len(c['title']) > 30 else c['title']
                level = c.get('level', 'N/A')
                faculty = c.get('faculty', 'TBA')
                if len(faculty) > 25:
                    faculty = faculty.split(',')[0]
                lines.append(f"| {code} | {title} | {level} | {faculty} |")
        
        lines.append(f"\n_Total: {len(self.sas_courses)} courses across {len(by_area)} subject areas_")
        lines.append("\n💡 _Ask about any course code for full details_")
        
        return '\n'.join(lines)
    
    def get_courses_by_semester(self, semester_num: int) -> str:
        """Get all courses for a specific semester"""
        semester_str = f"Semester {semester_num}"
        matching = []
        
        for course in self.all_courses:
            sem = course.get('semester', '')
            if semester_str.lower() in sem.lower():
                matching.append(course)
        
        if not matching:
            return f"❌ No courses found for Semester {semester_num}.\n\nNote: SAS courses use levels (100-400) instead of semesters."
        
        lines = [f"📚 **Semester {semester_num} Courses**\n"]
        lines.append("| # | Code | Course Title | Faculty | School |")
        lines.append("|---|------|--------------|---------|--------|")
        
        for i, course in enumerate(matching, 1):
            code = course['code']
            title = course['title'][:40] + "..." if len(course['title']) > 40 else course['title']
            faculty = course.get('faculty', 'TBA')
            if len(faculty) > 20:
                faculty = faculty.split(',')[0].split(' et ')[0]
            school = course['school']
            lines.append(f"| {i} | {code} | {title} | {faculty} | {school} |")
        
        lines.append(f"\n_Total: {len(matching)} courses in Semester {semester_num}_")
        return '\n'.join(lines)
    
    def get_course_faculty(self, course_name: str) -> str:
        """Find who teaches a specific course by name"""
        course_name_lower = course_name.lower().strip()
        
        # Search for matching courses
        matching_courses = []
        for course in self.all_courses:
            title_lower = course['title'].lower()
            # Check for exact or partial match
            if course_name_lower in title_lower or title_lower in course_name_lower:
                matching_courses.append(course)
            # Also check for keyword matches
            elif all(word in title_lower for word in course_name_lower.split() if len(word) > 2):
                matching_courses.append(course)
        
        if not matching_courses:
            return f"❌ Could not find a course matching '{course_name}'.\n\nTry searching with the course code or use 'List SCDS courses' to see all courses."
        
        if len(matching_courses) == 1:
            course = matching_courses[0]
            faculty = course.get('faculty', 'To Be Announced')
            lines = [f"👨‍🏫 **{course['title']}** ({course['code']})\n"]
            lines.append(f"**Faculty:** {faculty}")
            lines.append(f"**School:** {course.get('school_full_name', course['school'])}")
            if course.get('semester'):
                lines.append(f"**Semester:** {course['semester']}")
            return '\n'.join(lines)
        else:
            lines = [f"📚 **Found {len(matching_courses)} courses matching '{course_name}':**\n"]
            for course in matching_courses:
                faculty = course.get('faculty', 'TBA')
                lines.append(f"• **{course['title']}** ({course['code']})")
                lines.append(f"  👨‍🏫 Faculty: {faculty}")
                lines.append(f"  🏫 School: {course['school']}\n")
            return '\n'.join(lines)
    
    # ==================== CROSS-SCHOOL RECOMMENDATIONS ====================
    
    def get_cross_school_recommendations(self, interest: str = None) -> str:
        """Get cross-school course pathway recommendations"""
        if interest:
            interest_lower = interest.lower()
            matching_rec = None
            for key, rec in self.cross_school_recs.items():
                if any(word in interest_lower for word in key.split('_')) or \
                   any(word in interest_lower for word in rec['name'].lower().split()):
                    matching_rec = rec
                    break
            
            if matching_rec:
                lines = [f"🔗 **{matching_rec['name']}**"]
                lines.append(f"_{matching_rec['description']}_\n")
                
                lines.append("**SCDS Courses:**")
                for code in matching_rec['scds_courses']:
                    course = self.get_course_by_code(code)
                    if course:
                        lines.append(f"  • {course['title']} ({code})")
                
                lines.append("\n**SAS Courses:**")
                for code in matching_rec['sas_courses']:
                    course = self.get_course_by_code(code)
                    if course:
                        lines.append(f"  • {course['title']} ({code})")
                
                lines.append(f"\n**Career Paths:** {', '.join(matching_rec['career_paths'])}")
                return '\n'.join(lines)
        
        # Show all recommendations
        lines = ["🔗 **Cross-School Course Pathways:**\n"]
        for key, rec in self.cross_school_recs.items():
            lines.append(f"**{rec['name']}**")
            lines.append(f"  _{rec['description']}_")
            lines.append(f"  Careers: {', '.join(rec['career_paths'])}\n")
        
        return '\n'.join(lines)
    
    # ==================== MAIN RESPONSE HANDLER ====================
    
    def get_response(self, query: str) -> str:
        """Main response handler"""
        query_lower = query.lower().strip()
        
        # Course code pattern
        code_pattern = r'\b([A-Za-z]{2,4}\d{2,4}[A-Za-z]?)\b'
        codes_found = re.findall(code_pattern, query, re.IGNORECASE)
        
        # ========== COURSE CODE WITH "WHO TEACHES" ==========
        # Handle "who teaches CDS301" type queries first
        if codes_found and any(w in query_lower for w in ['who', 'faculty', 'professor', 'teach', 'instructor']):
            code = codes_found[0].upper()
            course = self.get_course_by_code(code)
            if course:
                faculty = course.get('faculty', 'To Be Announced')
                lines = [f"👨‍🏫 **{course['title']}** ({code})\n"]
                lines.append(f"**Faculty:** {faculty}")
                lines.append(f"**School:** {course.get('school_full_name', course['school'])}")
                if course.get('semester'):
                    lines.append(f"**Semester:** {course['semester']}")
                return '\n'.join(lines)
        
        # ========== "WHO TEACHES X" QUERIES (by course name) ==========
        # Handle queries like "who teaches computer vision" or "who is teaching deep learning"
        who_teaches_patterns = [
            r'who\s+(?:is\s+)?teach(?:es|ing)?\s+(.+?)(?:\?|$)',
            r'(?:which|what)\s+(?:professor|faculty|teacher)\s+teach(?:es|ing)?\s+(.+?)(?:\?|$)',
            r'(.+?)\s+(?:is\s+)?taught\s+by\s+(?:whom|who)',
            r'faculty\s+(?:for|of)\s+(.+?)(?:\?|$)',
            r'professor\s+(?:for|of)\s+(.+?)(?:\?|$)',
        ]
        
        for pattern in who_teaches_patterns:
            match = re.search(pattern, query_lower)
            if match:
                course_name = match.group(1).strip()
                if course_name and len(course_name) > 2:
                    return self.get_course_faculty(course_name)
        
        # ========== COMPARISON FEATURE ==========
        if 'compare' in query_lower or 'vs' in query_lower or 'versus' in query_lower or 'difference' in query_lower:
            if len(codes_found) >= 2:
                return self.compare_courses(codes_found[0], codes_found[1])
            return "Please provide two course codes to compare. Example: 'Compare CS101 vs CDS204'"
        
        # ========== SEMESTER FILTER ==========
        semester_match = re.search(r'semester\s*(\d)|sem\s*(\d)|(\d)(?:st|nd|rd|th)\s*semester', query_lower)
        if semester_match and any(w in query_lower for w in ['semester', 'sem', 'course']):
            sem_num = semester_match.group(1) or semester_match.group(2) or semester_match.group(3)
            return self.get_courses_by_semester(int(sem_num))
        
        # ========== COURSE DETAILS FEATURES ==========
        if codes_found:
            code = codes_found[0].upper()
            
            if any(w in query_lower for w in ['outcome', 'learn', 'will i learn', 'what will']):
                return self.get_course_outcomes(code)
            
            if any(w in query_lower for w in ['syllabus', 'topics', 'content', 'cover']):
                return self.get_course_syllabus(code)
            
            if any(w in query_lower for w in ['assessment', 'exam', 'grading', 'marks', 'evaluation']):
                return self.get_course_assessment(code)
            
            if any(w in query_lower for w in ['textbook', 'book', 'reference', 'reading']):
                return self.get_course_textbooks(code)
            
            if any(w in query_lower for w in ['after', 'next', 'then what', 'follow']):
                return self.get_next_courses(code)
            
            if any(w in query_lower for w in ['prerequisite', 'prereq', 'need', 'require', 'before']):
                course = self.get_course_by_code(code)
                if course:
                    return f"**Prerequisites for {course['title']} ({code}):**\n{course.get('prerequisites', 'None')}"
            
            # Default: show full details
            if any(w in query_lower for w in ['detail', 'about', 'info', 'tell me', 'show', 'what is']):
                course = self.get_course_by_code(code)
                if course:
                    return self.format_course_details(course, 'full')
        
        # ========== LEARNING PATH FEATURES ==========
        if any(w in query_lower for w in ['path', 'roadmap', 'journey', 'career', 'become']):
            # Extract interest
            for interest in ['machine learning', 'ml', 'data engineering', 'cybersecurity', 
                           'security', 'psychology', 'economics', 'ai', 'deep learning']:
                if interest in query_lower:
                    return self.get_learning_path(interest)
            return self.get_learning_path(query)
        
        if 'no prerequisite' in query_lower or 'no prereq' in query_lower or 'without prerequisite' in query_lower:
            school = None
            if 'scds' in query_lower:
                school = 'SCDS'
            elif 'sas' in query_lower:
                school = 'SAS'
            return self.get_no_prereq_courses(school)
        
        if any(w in query_lower for w in ['beginner', 'start', 'introduction', 'introductory', 'new to']):
            return self.get_beginner_courses()
        
        if any(w in query_lower for w in ['next course', 'what after', 'after this']):
            if codes_found:
                return self.get_next_courses(codes_found[0])
        
        # ========== CROSS-SCHOOL RECOMMENDATIONS ==========
        if any(w in query_lower for w in ['cross-school', 'cross school', 'both school', 'combine', 'interdisciplinary']):
            for interest in ['data science', 'ai', 'cognitive', 'tech society', 'economics', 'biology', 'behavioral']:
                if interest in query_lower:
                    return self.get_cross_school_recommendations(interest)
            return self.get_cross_school_recommendations()
        
        # ========== FACULTY QUERIES ==========
        # List all faculty
        if ('all' in query_lower or 'list' in query_lower) and 'faculty' in query_lower:
            return self.list_all_faculty()
        
        # Check for faculty-related queries first with improved patterns
        faculty_keywords = ['teach', 'taught', 'professor', 'faculty', 'instructor', 'by dr', 'by mr', 'by ms', 'dr.', 'mr.', 'ms.', 'prof']
        if any(w in query_lower for w in faculty_keywords) or re.search(r'\b(who|which|what).*(teach|course)', query_lower):
            # Extract faculty name with multiple patterns
            name_patterns = [
                r'(?:courses?\s+(?:does|by|of|taught by)\s+)([a-z\s\.]+?)(?:\s+teach|\?|$)',
                r'(?:what|which)\s+(?:courses?\s+)?(?:does\s+)?([a-z\s\.]+?)\s+teach',
                r'(?:dr\.|mr\.|ms\.|prof\.?)\s*([a-z\s]+)',
                r'(?:taught by|teaches|by)\s+([a-z\s\.]+)',
                r'courses?\s+(?:of|by)\s+([a-z\s\.]+)',
                r'([a-z]+\s+[a-z]+(?:\s+[a-z])?)\s+teach',
            ]
            
            for pattern in name_patterns:
                match = re.search(pattern, query_lower)
                if match:
                    name = match.group(1).strip()
                    # Clean up the name
                    name = re.sub(r'\s+', ' ', name).strip()
                    if len(name) > 2 and name not in ['the', 'all', 'any']:
                        result = self.get_faculty_courses(name)
                        if '❌' not in result or 'Did you mean' in result:
                            return result
            
            # If no pattern matched, try to extract any name-like words
            words = query_lower.split()
            potential_names = []
            for i, word in enumerate(words):
                if word[0].isalpha() and len(word) > 2 and word not in ['what', 'which', 'does', 'teach', 'teaches', 'course', 'courses', 'the', 'all', 'list', 'show', 'tell']:
                    potential_names.append(word)
            
            if len(potential_names) >= 1:
                name = ' '.join(potential_names[:3])  # Take up to 3 words as name
                return self.get_faculty_courses(name)
        
        # ========== SCHOOL COURSE LISTINGS ==========
        if 'scds' in query_lower and ('course' in query_lower or 'list' in query_lower):
            return self.list_scds_courses()
        
        if 'sas' in query_lower and ('course' in query_lower or 'list' in query_lower):
            return self.list_sas_courses()
        
        # ========== HELP ==========
        if query_lower in ['help', '?', 'what can you do', 'commands']:
            return self._get_help()
        
        # ========== SEMANTIC SEARCH FALLBACK ==========
        results = self.semantic_search(query, top_k=5)
        
        if results:
            lines = [f"🔍 **Found {len(results)} relevant courses:**\n"]
            for r in results:
                course = r['course']
                lines.append(f"**{course['title']}** ({course['code']}) - {course['school']}")
                if course.get('description'):
                    lines.append(f"  _{course['description'][:100]}..._\n")
            
            lines.append("\n_Ask about a specific course code for more details!_")
            return '\n'.join(lines)
        
        return "I couldn't find relevant information. Try asking about specific courses, faculty, or use 'help' to see available commands."
    
    def _get_help(self) -> str:
        """Return help message"""
        return """
🤖 **Course Catalog Chatbot - Help**

**📚 Course Information:**
• "Tell me about CS101" - Full course details
• "What are the outcomes of CDS301?" - Learning outcomes
• "Syllabus of STAT102" - Topics covered
• "Assessment for CS304" - Grading breakdown
• "Textbooks for CDS401" - Recommended books

**🔍 Search & Compare:**
• "Compare CS101 vs CDS204" - Side-by-side comparison
• "Courses about machine learning" - Search by topic
• "What courses does Dr. Ram Prasad teach?" - Faculty search

**🎯 Learning Paths & Recommendations:**
• "Learning path for machine learning" - Complete roadmap
• "What to take after CS101?" - Next courses
• "Courses with no prerequisites" - Easy starts
• "Beginner courses" - Introductory courses
• "Cross-school recommendations for AI" - Interdisciplinary paths

**🏫 Browse Schools:**
• "List SCDS courses" - All CS/DS courses
• "List SAS courses" - Arts & Sciences courses
"""


def main():
    """Test the chatbot"""
    chatbot = EnhancedChatbot()
    
    print("Enhanced Course Catalog Chatbot initialized!")
    print("Type 'quit' to exit, 'help' for commands\n")
    
    while True:
        query = input("You: ").strip()
        if query.lower() in ['quit', 'exit', 'q']:
            break
        if not query:
            continue
        
        response = chatbot.get_response(query)
        print(f"\nBot: {response}\n")


if __name__ == "__main__":
    main()
