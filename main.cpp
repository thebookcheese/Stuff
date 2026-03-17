#include <iostream>
#include <string>
#include <cmath>
#include <regex>
#include <unordered_map>

int Func1() {
  int numInput; // input int
  std::cout << "Input a number \n"; // number input
  std::cin >> numInput; // input goes to numberinput
  std::cout << numInput << "\n"; // output numberinput
  return 0;

}

std::string Func2(std::string strInput) {
  std::unordered_map<std::string, std::string> regexMap = { // map (basically a dictionary) -> list of regexes and replacements
    {"[u]", "nuclear"},
    {"[b]", "underwater"},
    {"[a]", "building"},
    {"[n]", "apple"},
    {"[wa]", "hamburger"},
    {"[e]{0,2}", "soup"}
  };
  std::string result = strInput; // sets result to input string
  for (auto& pair : regexMap) { // for each pair in the map, replace all occurrences of the regex with the replacement string
    result = std::regex_replace(result, std::regex(pair.first), pair.second);
  }
  return result; // return the edited string

}

void Other() {
  std::string Fuh; // fuh
  std::cout << "Hello World! \n"; // output hello world
  std::cout << "I am john. Who are you? \n"; // funnies
  std::getline(std::cin, Fuh); // gets input (wow!!)
  std::cout << Fuh << " is stupid \n";// insults user bc why not
}

int main() { // main
  Func1(); // calls function 1
  std::string res = Func2("hamburgers are pretty cool in my personal opinion"); // calls function 2 with input string
  std::cout << res << "\n"; // outputs result of function 2
  return 0; // terminate (in terminator voice) program
}