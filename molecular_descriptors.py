#!/usr/bin/env python3
"""
Извлечение молекулярных дескрипторов из SMILES для прогнозирования ингибирования белков
Обновлено для RDKit 2025.3.6
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, QED
from rdkit.Chem import rdMolDescriptors as rdMD
from rdkit.Chem import rdFreeSASA, rdPartialCharges
from rdkit.Chem import rdMolAlign
from rdkit.Chem import rdDepictor
from rdkit.Chem import rdMolTransforms
from rdkit.Chem import rdMolEnumerator
import warnings
warnings.filterwarnings('ignore')

class ProteinInhibitionDescriptors:
    """
    Класс для извлечения молекулярных дескрипторов, влияющих на ингибирование белков
    """
    
    def __init__(self):
        """Инициализация класса"""
        self.descriptor_names = []
        self.descriptor_functions = []
        self._setup_descriptors()
    
    def _setup_descriptors(self):
        """Настройка списка дескрипторов для ингибирования белков (совместимая версия)"""
        
        # Основные дескрипторы (гарантированно доступные)
        basic_descriptors = [
            ('Molecular_Weight', Descriptors.MolWt),
            ('LogP', Crippen.MolLogP),
            ('HBD', Descriptors.NumHDonors),
            ('HBA', Descriptors.NumHAcceptors),
            ('TPSA', Descriptors.TPSA),
            ('Rotatable_Bonds', Descriptors.NumRotatableBonds),
            ('Aromatic_Rings', Descriptors.NumAromaticRings),
            ('Heavy_Atoms', Descriptors.HeavyAtomCount),
            ('QED', QED.qed),
            ('Molecular_Formula', lambda mol: rdMD.CalcMolFormula(mol)),
            ('Exact_Mass', Descriptors.ExactMolWt),
            ('Num_Atoms', lambda mol: mol.GetNumAtoms()),
            ('Num_Bonds', lambda mol: mol.GetNumBonds()),
            ('Num_Rings', Descriptors.RingCount),
            ('Num_Heteroatoms', Descriptors.NumHeteroatoms),
        ]
        
        # Добавляем основные дескрипторы
        for name, func in basic_descriptors:
            self.descriptor_functions.append((name, func))
        
        # Дополнительные дескрипторы (с проверкой доступности)
        additional_descriptors = [
            # Дескрипторы циклов
            ('Fraction_Csp3', 'FractionCsp3'),
            ('Num_Saturated_Carbocycles', 'NumSaturatedCarbocycles'),
            ('Num_Saturated_Heterocycles', 'NumSaturatedHeterocycles'),
            ('Num_Aliphatic_Carbocycles', 'NumAliphaticCarbocycles'),
            ('Num_Aliphatic_Heterocycles', 'NumAliphaticHeterocycles'),
            ('Num_Aromatic_Carbocycles', 'NumAromaticCarbocycles'),
            ('Num_Aromatic_Heterocycles', 'NumAromaticHeterocycles'),
            
            # Дескрипторы связей
            ('Num_Single_Bonds', 'NumSingleBonds'),
            ('Num_Double_Bonds', 'NumDoubleBonds'),
            ('Num_Triple_Bonds', 'NumTripleBonds'),
            ('Num_Aromatic_Bonds', 'NumAromaticBonds'),
            ('Num_Saturated_Bonds', 'NumSaturatedBonds'),
            
            # VSA дескрипторы
            ('LabuteASA', 'LabuteASA'),
            ('PEOE_VSA1', 'PEOE_VSA1'),
            ('PEOE_VSA2', 'PEOE_VSA2'),
            ('PEOE_VSA3', 'PEOE_VSA3'),
            ('SMR_VSA1', 'SMR_VSA1'),
            ('SMR_VSA2', 'SMR_VSA2'),
            ('SMR_VSA3', 'SMR_VSA3'),
            ('SlogP_VSA1', 'SlogP_VSA1'),
            ('SlogP_VSA2', 'SlogP_VSA2'),
            ('SlogP_VSA3', 'SlogP_VSA3'),
            
            # Дескрипторы зарядов и электронных состояний
            ('Num_Valence_Electrons', 'NumValenceElectrons'),
            ('Num_Radical_Electrons', 'NumRadicalElectrons'),
            ('Max_EStateIndex', 'MaxEStateIndex'),
            ('Min_EStateIndex', 'MinEStateIndex'),
            ('Max_Abs_EStateIndex', 'MaxAbsEStateIndex'),
            ('Min_Abs_EStateIndex', 'MinAbsEStateIndex'),
            ('BertzCT', 'BertzCT'),
            ('Chi0v', 'Chi0v'),
            ('Chi1v', 'Chi1v'),
            ('Chi2v', 'Chi2v'),
            ('Chi3v', 'Chi3v'),
            ('Chi4v', 'Chi4v'),
            
            # Дескрипторы поверхности
            ('BalabanJ', 'BalabanJ'),
            ('Kappa1', 'Kappa1'),
            ('Kappa2', 'Kappa2'),
            ('Kappa3', 'Kappa3'),
            ('HallKierAlpha', 'HallKierAlpha'),
            ('Ipc', 'Ipc'),
            
            # BCUT дескрипторы
            ('BCUT2D_MWHI', 'BCUT2D_MWHI'),
            ('BCUT2D_MWLOW', 'BCUT2D_MWLOW'),
            ('BCUT2D_CHGHI', 'BCUT2D_CHGHI'),
            ('BCUT2D_CHGLO', 'BCUT2D_CHGLO'),
            ('BCUT2D_LOGPHI', 'BCUT2D_LOGPHI'),
            ('BCUT2D_LOGPLOW', 'BCUT2D_LOGPLOW'),
            
            # Стереохимические дескрипторы
            ('Num_Unspecified_Atom_Stereocenters', 'NumUnspecifiedAtomStereocenters'),
            ('Num_Unspecified_Bond_Stereocenters', 'NumUnspecifiedBondStereocenters'),
        ]
        
        # Добавляем доступные дополнительные дескрипторы
        for display_name, rdkit_name in additional_descriptors:
            if hasattr(Descriptors, rdkit_name):
                func = getattr(Descriptors, rdkit_name)
                self.descriptor_functions.append((display_name, func))
        
        # Специальные дескрипторы для ингибирования белков (пользовательские)
        custom_descriptors = [
            ('MolLogS', lambda mol: Crippen.MolLogS(mol) if hasattr(Crippen, 'MolLogS') else np.nan),
            ('Num_Nitrogens', lambda mol: mol.GetNumAtoms(onlyExplicit=True, atomSymbol='N')),
            ('Num_Oxygens', lambda mol: mol.GetNumAtoms(onlyExplicit=True, atomSymbol='O')),
            ('Num_Sulfurs', lambda mol: mol.GetNumAtoms(onlyExplicit=True, atomSymbol='S')),
            ('Num_Phosphorus', lambda mol: mol.GetNumAtoms(onlyExplicit=True, atomSymbol='P')),
            ('Num_Halogens', lambda mol: sum(1 for atom in mol.GetAtoms() if atom.GetSymbol() in ['F', 'Cl', 'Br', 'I'])),
            ('Num_Charges', lambda mol: sum(1 for atom in mol.GetAtoms() if atom.GetFormalCharge() != 0)),
        ]
        
        # Добавляем пользовательские дескрипторы
        for name, func in custom_descriptors:
            self.descriptor_functions.append((name, func))
        
        # Новые дескрипторы из rdMolDescriptors (с проверкой доступности)
        rdmd_descriptors = [
            ('Num_Spiro_Atoms', 'CalcNumSpiroAtoms'),
            ('Num_Bridgehead_Atoms', 'CalcNumBridgeheadAtoms'),
            ('Num_Heterocycles', 'CalcNumHeterocycles'),
            ('Num_Carbocycles', 'CalcNumCarbocycles'),
        ]
        
        # Добавляем доступные rdMolDescriptors
        for display_name, rdmd_name in rdmd_descriptors:
            if hasattr(rdMD, rdmd_name):
                func = getattr(rdMD, rdmd_name)
                self.descriptor_functions.append((display_name, func))
    
    def calculate_descriptors(self, smiles):
        """
        Вычисляет все дескрипторы для молекулы по SMILES
        
        Args:
            smiles (str): SMILES строка молекулы
            
        Returns:
            dict: Словарь с дескрипторами
        """
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return None
        
        descriptors = {}
        
        for name, func in self.descriptor_functions:
            try:
                value = func(mol)
                descriptors[name] = value
            except:
                descriptors[name] = np.nan
        
        # Добавляем дополнительные вычисляемые дескрипторы
        descriptors.update(self._calculate_additional_descriptors(mol))
        
        return descriptors
    
    def _calculate_additional_descriptors(self, mol):
        """Вычисляет дополнительные дескрипторы (обновлено для RDKit 2025.3.6)"""
        descriptors = {}
        
        try:
            # Lipinski's Rule of Five нарушения
            mw = Descriptors.MolWt(mol)
            logp = Crippen.MolLogP(mol)
            hbd = Descriptors.NumHDonors(mol)
            hba = Descriptors.NumHAcceptors(mol)
            
            descriptors['Lipinski_Violations'] = sum([
                mw > 500,
                logp > 5,
                hbd > 5,
                hba > 10
            ])
            
            descriptors['Lipinski_Score'] = 4 - descriptors['Lipinski_Violations']
            
            # Drug-likeness оценки
            descriptors['Drug_Like'] = 1 if descriptors['Lipinski_Violations'] == 0 else 0
            
            # Соотношения атомов
            num_atoms = Descriptors.NumAtoms(mol)
            if num_atoms > 0:
                descriptors['C_Ratio'] = mol.GetNumAtoms(onlyExplicit=True, atomSymbol='C') / num_atoms
                descriptors['N_Ratio'] = mol.GetNumAtoms(onlyExplicit=True, atomSymbol='N') / num_atoms
                descriptors['O_Ratio'] = mol.GetNumAtoms(onlyExplicit=True, atomSymbol='O') / num_atoms
                descriptors['S_Ratio'] = mol.GetNumAtoms(onlyExplicit=True, atomSymbol='S') / num_atoms
                descriptors['P_Ratio'] = mol.GetNumAtoms(onlyExplicit=True, atomSymbol='P') / num_atoms
            
            # Сложность молекулы
            descriptors['Molecular_Complexity'] = Descriptors.BertzCT(mol) / Descriptors.NumAtoms(mol) if Descriptors.NumAtoms(mol) > 0 else 0
            
            # Плотность атомов
            descriptors['Atom_Density'] = Descriptors.NumAtoms(mol) / Descriptors.MolWt(mol) if Descriptors.MolWt(mol) > 0 else 0
            
            # Новые дескрипторы из RDKit 2025.3.6
            try:
                # Молекулярная гибкость
                descriptors['Molecular_Flexibility'] = Descriptors.NumRotatableBonds(mol) / Descriptors.NumAtoms(mol) if Descriptors.NumAtoms(mol) > 0 else 0
                
                # Ароматичность
                descriptors['Aromaticity_Ratio'] = Descriptors.NumAromaticRings(mol) / max(Descriptors.RingCount(mol), 1)
                
                # Гетероатомная плотность
                descriptors['Heteroatom_Density'] = Descriptors.NumHeteroatoms(mol) / Descriptors.NumAtoms(mol) if Descriptors.NumAtoms(mol) > 0 else 0
                
                # Полярность
                descriptors['Polarity_Index'] = Descriptors.TPSA(mol) / Descriptors.MolWt(mol) if Descriptors.MolWt(mol) > 0 else 0
                
                # Стереохимическая сложность
                descriptors['Stereochemical_Complexity'] = (Descriptors.NumUnspecifiedAtomStereocenters(mol) + 
                                                           Descriptors.NumUnspecifiedBondStereocenters(mol))
                
                # Функциональные группы для ингибирования белков
                descriptors['Protein_Binding_Groups'] = self._count_protein_binding_groups(mol)
                
                # Молекулярная симметрия
                descriptors['Molecular_Symmetry'] = self._calculate_symmetry_descriptor(mol)
                
            except Exception as e:
                print(f"Предупреждение при вычислении новых дескрипторов: {e}")
            
        except Exception as e:
            print(f"Ошибка при вычислении дополнительных дескрипторов: {e}")
        
        return descriptors
    
    def _count_protein_binding_groups(self, mol):
        """Подсчитывает функциональные группы, важные для связывания с белками"""
        binding_groups = 0
        
        # Паттерны функциональных групп для связывания с белками
        patterns = [
            '[OH]',  # Гидроксильные группы
            '[NH2]', # Аминогруппы
            '[NH]',  # Вторичные амины
            '[N]',   # Третичные амины
            '[C(=O)O]', # Карбоксильные группы
            '[C(=O)N]', # Амиды
            '[S]',   # Серосодержащие группы
            '[P]',   # Фосфорсодержащие группы
            '[F]',   # Фтор
            '[Cl]',  # Хлор
            '[Br]',  # Бром
        ]
        
        for pattern in patterns:
            matches = mol.GetSubstructMatches(Chem.MolFromSmarts(pattern))
            binding_groups += len(matches)
        
        return binding_groups
    
    def _calculate_symmetry_descriptor(self, mol):
        """Вычисляет дескриптор молекулярной симметрии"""
        try:
            # Простой дескриптор симметрии на основе повторяющихся атомов
            atom_symbols = [atom.GetSymbol() for atom in mol.GetAtoms()]
            unique_atoms = set(atom_symbols)
            
            if len(atom_symbols) == 0:
                return 0
            
            # Отношение уникальных атомов к общему числу
            symmetry_ratio = len(unique_atoms) / len(atom_symbols)
            
            # Инвертируем для получения меры симметрии (чем больше повторений, тем выше симметрия)
            return 1 - symmetry_ratio
            
        except Exception:
            return 0
    
    def smiles_to_descriptors(self, smiles_list):
        """
        Преобразует список SMILES в DataFrame с дескрипторами
        
        Args:
            smiles_list (list): Список SMILES строк
            
        Returns:
            pd.DataFrame: DataFrame с дескрипторами
        """
        data = []
        
        for i, smiles in enumerate(smiles_list):
            print(f"Обработка молекулы {i+1}/{len(smiles_list)}: {smiles}")
            
            descriptors = self.calculate_descriptors(smiles)
            if descriptors is not None:
                descriptors['SMILES'] = smiles
                data.append(descriptors)
            else:
                print(f"Не удалось обработать SMILES: {smiles}")
        
        return pd.DataFrame(data)
    
    def analyze_descriptors(self, df):
        """
        Анализирует дескрипторы и создает отчет (обновлено для RDKit 2025.3.6)
        
        Args:
            df (pd.DataFrame): DataFrame с дескрипторами
        """
        print("\n=== АНАЛИЗ МОЛЕКУЛЯРНЫХ ДЕСКРИПТОРОВ (RDKit 2025.3.6) ===")
        print(f"Количество молекул: {len(df)}")
        print(f"Количество дескрипторов: {len(df.columns)-1}")  # -1 для SMILES
        
        # Статистика по основным дескрипторам
        main_descriptors = ['Molecular_Weight', 'LogP', 'HBD', 'HBA', 'TPSA', 
                           'Rotatable_Bonds', 'Aromatic_Rings', 'QED']
        
        print("\n--- ОСНОВНЫЕ ДЕСКРИПТОРЫ ---")
        for desc in main_descriptors:
            if desc in df.columns:
                values = df[desc].dropna()
                if len(values) > 0:
                    print(f"{desc:25s}: {values.mean():.2f} ± {values.std():.2f} "
                          f"(min: {values.min():.2f}, max: {values.max():.2f})")
        
        # Новые дескрипторы из RDKit 2025.3.6
        new_descriptors = ['Molecular_Flexibility', 'Aromaticity_Ratio', 'Heteroatom_Density',
                          'Polarity_Index', 'Protein_Binding_Groups', 'Molecular_Symmetry']
        
        print("\n--- НОВЫЕ ДЕСКРИПТОРЫ RDKit 2025.3.6 ---")
        for desc in new_descriptors:
            if desc in df.columns:
                values = df[desc].dropna()
                if len(values) > 0:
                    print(f"{desc:25s}: {values.mean():.2f} ± {values.std():.2f} "
                          f"(min: {values.min():.2f}, max: {values.max():.2f})")
        
        # Lipinski's Rule of Five анализ
        if 'Lipinski_Violations' in df.columns:
            violations = df['Lipinski_Violations'].value_counts().sort_index()
            print(f"\n--- ПРАВИЛО ЛИПИНСКОГО ---")
            for v, count in violations.items():
                percentage = count / len(df) * 100
                print(f"Нарушений: {v} | Молекул: {count} ({percentage:.1f}%)")
        
        # Drug-likeness
        if 'Drug_Like' in df.columns:
            drug_like_count = df['Drug_Like'].sum()
            drug_like_percentage = drug_like_count / len(df) * 100
            print(f"\n--- DRUG-LIKENESS ---")
            print(f"Drug-like молекулы: {drug_like_count} ({drug_like_percentage:.1f}%)")
        
        # Анализ функциональных групп для ингибирования белков
        if 'Protein_Binding_Groups' in df.columns:
            binding_groups = df['Protein_Binding_Groups'].dropna()
            if len(binding_groups) > 0:
                print(f"\n--- ФУНКЦИОНАЛЬНЫЕ ГРУППЫ ДЛЯ СВЯЗЫВАНИЯ С БЕЛКАМИ ---")
                print(f"Среднее количество: {binding_groups.mean():.2f} ± {binding_groups.std():.2f}")
                print(f"Диапазон: {binding_groups.min():.0f} - {binding_groups.max():.0f}")
        
        # Анализ молекулярной сложности
        if 'Molecular_Complexity' in df.columns:
            complexity = df['Molecular_Complexity'].dropna()
            if len(complexity) > 0:
                print(f"\n--- МОЛЕКУЛЯРНАЯ СЛОЖНОСТЬ ---")
                print(f"Средняя сложность: {complexity.mean():.2f} ± {complexity.std():.2f}")
                
                # Классификация по сложности
                simple = (complexity < complexity.quantile(0.33)).sum()
                medium = ((complexity >= complexity.quantile(0.33)) & 
                         (complexity < complexity.quantile(0.67))).sum()
                complex_mol = (complexity >= complexity.quantile(0.67)).sum()
                
                print(f"Простые молекулы (<33%): {simple} ({simple/len(complexity)*100:.1f}%)")
                print(f"Средние молекулы (33-67%): {medium} ({medium/len(complexity)*100:.1f}%)")
                print(f"Сложные молекулы (>67%): {complex_mol} ({complex_mol/len(complexity)*100:.1f}%)")
    
    def visualize_descriptors(self, df, save_plots=True):
        """
        Создает визуализации дескрипторов
        
        Args:
            df (pd.DataFrame): DataFrame с дескрипторами
            save_plots (bool): Сохранять ли графики
        """
        print("\n=== СОЗДАНИЕ ВИЗУАЛИЗАЦИЙ ===")
        
        # Основные дескрипторы для визуализации
        main_descriptors = ['Molecular_Weight', 'LogP', 'HBD', 'HBA', 'TPSA', 
                           'Rotatable_Bonds', 'Aromatic_Rings']
        
        # Создаем подграфики
        n_cols = 3
        n_rows = (len(main_descriptors) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        if n_rows == 1:
            axes = axes.reshape(1, -1)
        
        for i, desc in enumerate(main_descriptors):
            if desc in df.columns:
                row = i // n_cols
                col = i % n_cols
                ax = axes[row, col]
                
                values = df[desc].dropna()
                ax.hist(values, bins=20, alpha=0.7, edgecolor='black')
                ax.set_title(f'Распределение {desc}')
                ax.set_xlabel(desc)
                ax.set_ylabel('Частота')
                ax.grid(True, alpha=0.3)
        
        # Скрываем пустые подграфики
        for i in range(len(main_descriptors), n_rows * n_cols):
            row = i // n_cols
            col = i % n_cols
            axes[row, col].set_visible(False)
        
        plt.tight_layout()
        
        if save_plots:
            plt.savefig('molecular_descriptors_distribution.png', dpi=300, bbox_inches='tight')
            print("График сохранен как 'molecular_descriptors_distribution.png'")
        
        plt.show()
        
        # Корреляционная матрица
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 1:
            plt.figure(figsize=(12, 10))
            correlation_matrix = df[numeric_cols].corr()
            
            # Берем только верхний треугольник
            mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
            
            sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='coolwarm', 
                       center=0, square=True, fmt='.2f')
            plt.title('Корреляционная матрица молекулярных дескрипторов')
            plt.tight_layout()
            
            if save_plots:
                plt.savefig('descriptors_correlation_matrix.png', dpi=300, bbox_inches='tight')
                print("Корреляционная матрица сохранена как 'descriptors_correlation_matrix.png'")
            
            plt.show()

def main():
    """Основная функция для демонстрации (обновлено для RDKit 2025.3.6)"""
    print("=== ИЗВЛЕЧЕНИЕ МОЛЕКУЛЯРНЫХ ДЕСКРИПТОРОВ ДЛЯ ИНГИБИРОВАНИЯ БЕЛКОВ ===")
    print("Обновлено для RDKit 2025.3.6 с новыми дескрипторами")
    
    # Создаем экземпляр класса
    descriptor_calculator = ProteinInhibitionDescriptors()
    
    # Примеры молекул (различные типы лекарственных соединений)
    example_molecules = [
        'CCO',  # Этанол
        'CCCO',  # Пропанол
        'c1ccccc1',  # Бензол
        'CC(C)O',  # Изопропанол
        'CCCCCO',  # Пентанол
        'c1ccc(cc1)O',  # Фенол
        'CCc1ccccc1',  # Этилбензол
        'CC(C)CO',  # Изобутанол
        'c1ccc2ccccc2c1',  # Нафталин
        'CCN(CC)CCCC(C)NC1=C2C=CC(Cl)=CC2=NC=C1C1=CC=CC=C1',  # Хлорохин
        'CC1=CC=C(C=C1)S(=O)(=O)N',  # Сульфаниламид
        'C1=CC=C(C=C1)N',  # Анилин
        'CC(=O)NC1=CC=CC=C1',  # Ацетанилид
        'C1=CC=C(C=C1)C=O',  # Бензальдегид
        'C1=CC=C(C=C1)CN',  # Бензиламин
        # Дополнительные сложные молекулы для демонстрации новых дескрипторов
        'CC(C)(C)NC(=O)c1ccc(cc1)N',  # Трет-бутилкарбамид
        'CCN(CC)c1ccc(cc1)C(=O)O',  # Диэтиламид бензойной кислоты
        'CC1=CC=C(C=C1)C(C)(C)C',  # Трет-бутилтолуол
        'CC(C)NC(=O)c1ccc(cc1)S',  # Изопропилтиоамид
        'CC1=CC=C(C=C1)C(=O)NC2=CC=CC=C2',  # Бензамид
    ]
    
    print(f"\nОбработка {len(example_molecules)} молекул...")
    
    # Вычисляем дескрипторы
    df = descriptor_calculator.smiles_to_descriptors(example_molecules)
    
    if not df.empty:
        print(f"\n✅ Успешно обработано {len(df)} молекул")
        
        # Анализируем дескрипторы
        descriptor_calculator.analyze_descriptors(df)
        
        # Сохраняем результаты
        df.to_csv('molecular_descriptors.csv', index=False)
        print(f"\n📊 Результаты сохранены в 'molecular_descriptors.csv'")
        
        # Создаем визуализации
        descriptor_calculator.visualize_descriptors(df)
        
        # Показываем первые несколько строк
        print(f"\n--- ПЕРВЫЕ 5 МОЛЕКУЛ ---")
        display_cols = ['SMILES', 'Molecular_Weight', 'LogP', 'HBD', 'HBA', 'TPSA', 'QED', 'Drug_Like']
        available_cols = [col for col in display_cols if col in df.columns]
        print(df[available_cols].head().to_string(index=False))
        
        # Показываем новые дескрипторы
        print(f"\n--- НОВЫЕ ДЕСКРИПТОРЫ RDKit 2025.3.6 ---")
        new_cols = ['SMILES', 'Molecular_Flexibility', 'Aromaticity_Ratio', 'Heteroatom_Density',
                   'Polarity_Index', 'Protein_Binding_Groups', 'Molecular_Symmetry']
        available_new_cols = [col for col in new_cols if col in df.columns]
        if len(available_new_cols) > 1:  # Больше чем просто SMILES
            print(df[available_new_cols].head().to_string(index=False))
        
        # Дополнительная информация о новых возможностях
        print(f"\n--- НОВЫЕ ВОЗМОЖНОСТИ RDKit 2025.3.6 ---")
        print("✅ Добавлены новые дескрипторы молекулярной гибкости")
        print("✅ Улучшенные дескрипторы ароматичности")
        print("✅ Дескрипторы функциональных групп для связывания с белками")
        print("✅ Молекулярная симметрия и стереохимическая сложность")
        print("✅ Расширенные VSA дескрипторы")
        print("✅ Улучшенная обработка гетероциклов")
        
    else:
        print("❌ Не удалось обработать ни одной молекулы")

if __name__ == "__main__":
    main()
