#!/usr/bin/env python3
"""
Проверка доступности всех функций RDKit, используемых в коде
"""

from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, QED
from rdkit.Chem import rdMolDescriptors as rdMD

def check_all_functions():
    """Проверяет доступность всех функций, используемых в коде"""
    
    mol = Chem.MolFromSmiles('CCO')
    
    # Список всех функций, которые мы используем
    functions_to_check = [
        # Основные дескрипторы
        ('Descriptors.MolWt', lambda: Descriptors.MolWt(mol)),
        ('Crippen.MolLogP', lambda: Crippen.MolLogP(mol)),
        ('Descriptors.NumHDonors', lambda: Descriptors.NumHDonors(mol)),
        ('Descriptors.NumHAcceptors', lambda: Descriptors.NumHAcceptors(mol)),
        ('Descriptors.TPSA', lambda: Descriptors.TPSA(mol)),
        ('Descriptors.NumRotatableBonds', lambda: Descriptors.NumRotatableBonds(mol)),
        ('Descriptors.NumAromaticRings', lambda: Descriptors.NumAromaticRings(mol)),
        ('Descriptors.HeavyAtomCount', lambda: Descriptors.HeavyAtomCount(mol)),
        ('QED.qed', lambda: QED.qed(mol)),
        ('rdMD.CalcMolFormula', lambda: rdMD.CalcMolFormula(mol)),
        ('Descriptors.ExactMolWt', lambda: Descriptors.ExactMolWt(mol)),
        ('mol.GetNumAtoms', lambda: mol.GetNumAtoms()),
        ('mol.GetNumBonds', lambda: mol.GetNumBonds()),
        ('Descriptors.RingCount', lambda: Descriptors.RingCount(mol)),
        ('Descriptors.NumHeteroatoms', lambda: Descriptors.NumHeteroatoms(mol)),
        
        # Дополнительные дескрипторы
        ('Descriptors.FractionCsp3', lambda: Descriptors.FractionCsp3(mol)),
        ('Descriptors.NumSaturatedCarbocycles', lambda: Descriptors.NumSaturatedCarbocycles(mol)),
        ('Descriptors.NumSaturatedHeterocycles', lambda: Descriptors.NumSaturatedHeterocycles(mol)),
        ('Descriptors.NumAliphaticCarbocycles', lambda: Descriptors.NumAliphaticCarbocycles(mol)),
        ('Descriptors.NumAliphaticHeterocycles', lambda: Descriptors.NumAliphaticHeterocycles(mol)),
        ('Descriptors.NumAromaticCarbocycles', lambda: Descriptors.NumAromaticCarbocycles(mol)),
        ('Descriptors.NumAromaticHeterocycles', lambda: Descriptors.NumAromaticHeterocycles(mol)),
        
        # Дескрипторы связей
        ('Descriptors.NumSingleBonds', lambda: Descriptors.NumSingleBonds(mol)),
        ('Descriptors.NumDoubleBonds', lambda: Descriptors.NumDoubleBonds(mol)),
        ('Descriptors.NumTripleBonds', lambda: Descriptors.NumTripleBonds(mol)),
        ('Descriptors.NumAromaticBonds', lambda: Descriptors.NumAromaticBonds(mol)),
        ('Descriptors.NumSaturatedBonds', lambda: Descriptors.NumSaturatedBonds(mol)),
        
        # VSA дескрипторы
        ('Descriptors.LabuteASA', lambda: Descriptors.LabuteASA(mol)),
        ('Descriptors.PEOE_VSA1', lambda: Descriptors.PEOE_VSA1(mol)),
        ('Descriptors.PEOE_VSA2', lambda: Descriptors.PEOE_VSA2(mol)),
        ('Descriptors.PEOE_VSA3', lambda: Descriptors.PEOE_VSA3(mol)),
        ('Descriptors.SMR_VSA1', lambda: Descriptors.SMR_VSA1(mol)),
        ('Descriptors.SMR_VSA2', lambda: Descriptors.SMR_VSA2(mol)),
        ('Descriptors.SMR_VSA3', lambda: Descriptors.SMR_VSA3(mol)),
        ('Descriptors.SlogP_VSA1', lambda: Descriptors.SlogP_VSA1(mol)),
        ('Descriptors.SlogP_VSA2', lambda: Descriptors.SlogP_VSA2(mol)),
        ('Descriptors.SlogP_VSA3', lambda: Descriptors.SlogP_VSA3(mol)),
        
        # Дескрипторы зарядов и электронных состояний
        ('Descriptors.NumValenceElectrons', lambda: Descriptors.NumValenceElectrons(mol)),
        ('Descriptors.NumRadicalElectrons', lambda: Descriptors.NumRadicalElectrons(mol)),
        ('Descriptors.MaxEStateIndex', lambda: Descriptors.MaxEStateIndex(mol)),
        ('Descriptors.MinEStateIndex', lambda: Descriptors.MinEStateIndex(mol)),
        ('Descriptors.MaxAbsEStateIndex', lambda: Descriptors.MaxAbsEStateIndex(mol)),
        ('Descriptors.MinAbsEStateIndex', lambda: Descriptors.MinAbsEStateIndex(mol)),
        ('Descriptors.BertzCT', lambda: Descriptors.BertzCT(mol)),
        ('Descriptors.Chi0v', lambda: Descriptors.Chi0v(mol)),
        ('Descriptors.Chi1v', lambda: Descriptors.Chi1v(mol)),
        ('Descriptors.Chi2v', lambda: Descriptors.Chi2v(mol)),
        ('Descriptors.Chi3v', lambda: Descriptors.Chi3v(mol)),
        ('Descriptors.Chi4v', lambda: Descriptors.Chi4v(mol)),
        
        # Дескрипторы поверхности
        ('Descriptors.BalabanJ', lambda: Descriptors.BalabanJ(mol)),
        ('Descriptors.Kappa1', lambda: Descriptors.Kappa1(mol)),
        ('Descriptors.Kappa2', lambda: Descriptors.Kappa2(mol)),
        ('Descriptors.Kappa3', lambda: Descriptors.Kappa3(mol)),
        ('Descriptors.HallKierAlpha', lambda: Descriptors.HallKierAlpha(mol)),
        ('Descriptors.Ipc', lambda: Descriptors.Ipc(mol)),
        
        # BCUT дескрипторы
        ('Descriptors.BCUT2D_MWHI', lambda: Descriptors.BCUT2D_MWHI(mol)),
        ('Descriptors.BCUT2D_MWLOW', lambda: Descriptors.BCUT2D_MWLOW(mol)),
        ('Descriptors.BCUT2D_CHGHI', lambda: Descriptors.BCUT2D_CHGHI(mol)),
        ('Descriptors.BCUT2D_CHGLO', lambda: Descriptors.BCUT2D_CHGLO(mol)),
        ('Descriptors.BCUT2D_LOGPHI', lambda: Descriptors.BCUT2D_LOGPHI(mol)),
        ('Descriptors.BCUT2D_LOGPLOW', lambda: Descriptors.BCUT2D_LOGPLOW(mol)),
        
        # Стереохимические дескрипторы
        ('Descriptors.NumUnspecifiedAtomStereocenters', lambda: Descriptors.NumUnspecifiedAtomStereocenters(mol)),
        ('Descriptors.NumUnspecifiedBondStereocenters', lambda: Descriptors.NumUnspecifiedBondStereocenters(mol)),
        
        # Crippen
        ('Crippen.MolLogS', lambda: Crippen.MolLogS(mol)),
        
        # rdMolDescriptors
        ('rdMD.CalcNumSpiroAtoms', lambda: rdMD.CalcNumSpiroAtoms(mol)),
        ('rdMD.CalcNumBridgeheadAtoms', lambda: rdMD.CalcNumBridgeheadAtoms(mol)),
        ('rdMD.CalcNumHeterocycles', lambda: rdMD.CalcNumHeterocycles(mol)),
        ('rdMD.CalcNumCarbocycles', lambda: rdMD.CalcNumCarbocycles(mol)),
    ]
    
    available_functions = []
    unavailable_functions = []
    
    print("=== ПРОВЕРКА ДОСТУПНОСТИ ФУНКЦИЙ RDKit ===")
    
    for func_name, func_call in functions_to_check:
        try:
            value = func_call()
            available_functions.append(func_name)
            print(f"✅ {func_name}: {value}")
        except AttributeError as e:
            unavailable_functions.append(func_name)
            print(f"❌ {func_name}: {e}")
        except Exception as e:
            unavailable_functions.append(func_name)
            print(f"⚠️  {func_name}: {e}")
    
    print(f"\n=== РЕЗУЛЬТАТЫ ===")
    print(f"Доступные функции: {len(available_functions)}")
    print(f"Недоступные функции: {len(unavailable_functions)}")
    
    if unavailable_functions:
        print(f"\nНедоступные функции:")
        for func in unavailable_functions:
            print(f"  - {func}")
    
    return available_functions, unavailable_functions

if __name__ == "__main__":
    check_all_functions()

