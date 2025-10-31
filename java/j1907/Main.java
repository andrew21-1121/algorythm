package j1907;

import java.util.Scanner;

class Molecule {

    public int c=0;
    public int h=0;
    public int o=0;

    public void add_atom(char atom, int count){
        if (atom == 'C') {
            this.c += count;
        } else if (atom == 'H') {
            this.h += count;
        } else {
            this.o += count;
        }
    }

    public Molecule(String str) {
        char atom = str.charAt(0); int count = 1;
        for (int i=1; i<str.length(); i++){
            try {
                count = Integer.parseInt(str.charAt(i)+"");
                this.add_atom(atom, count);
            } catch (NumberFormatException ex) {
                if (count == 1) {
                    this.add_atom(atom, count);
                    atom = str.charAt(i);
                } else {
                    atom = str.charAt(i);
                    count = 1;
                }
            }
        }
        try {
            Integer.parseInt(str.charAt(str.length()-1)+"");
        } catch (NumberFormatException ne) {
            this.add_atom(atom, count);
        }
    }

    public Molecule(int c, int h, int o) {
        this.c = c; this.h = h; this.o = o;
    }

    public boolean is_divisible_by(Molecule other) {
        boolean res = true;
        int share = -1;

        if (other.c != 0) {
            if (this.c % other.c == 0) share = this.c / other.c;
            else res = false;
        }
        if (res && other.h != 0) {
            if (this.h % other.h == 0 && (share == -1 || share == this.h / other.h)) share = this.h / other.h;
            else res = false;
        }
        if (res && other.o != 0) {
            if (this.o % other.o == 0 && (share == -1 || share == this.o / other.o)) share = this.o / other.o;
            else res = false; 
        }
        return res;
    }

    public int divide_by(Molecule other) {
        if (other.c != 0) return this.c/other.c;
        if (other.h != 0) return this.h/other.h;
        else return this.o/other.o;
    }

    public Molecule add(Molecule other) {
        return new Molecule(this.c+other.c, this.h+other.h, this.o+other.o);
    }

    public Molecule mult(int x) {
        return new Molecule(this.c*x, this.h*x, this.o*x);
    }

    public void printM() {
        System.out.println("C"+this.c+"H"+this.h+"O"+this.o);
    }
}


public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String input = sc.nextLine();
        
        int plus_idx = input.indexOf("+");
        int eq_idx = input.indexOf("=");
        Molecule m1Molecule = new Molecule(input.substring(0, plus_idx));
        Molecule m2Molecule = new Molecule(input.substring(plus_idx+1, eq_idx));
        Molecule m3Molecule = new Molecule(input.substring(eq_idx+1));

        // m1Molecule.printM(); m2Molecule.printM(); m3Molecule.printM();

        for (int x1=1; x1<11; x1++) {
            for (int x2=1; x2<11; x2++) {
                Molecule tempMolecule = m1Molecule.mult(x1).add(m2Molecule.mult(x2));
                // tempMolecule.printM();
                if (tempMolecule.is_divisible_by(m3Molecule)) {
                    System.out.println(x1 + " " + x2 + " " + tempMolecule.divide_by(m3Molecule));
                    return;
                }
            }
        }
        // System.out.println("ㅠㅠ");
    }
}
