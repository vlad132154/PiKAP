use std::{collections::HashMap, env, fs, process::ExitCode};

/// Результат анализа владеет словами и не зависит от времени жизни текста.
#[derive(Debug, PartialEq, Eq)]
struct Stats {
    lines: usize,
    words: usize,
    characters: usize,
    frequent: Vec<(String, usize)>,
}

/// Строка передаётся по неизменяемой ссылке: копировать её не нужно.
fn analyze(text: &str) -> Stats {
    let mut counts: HashMap<String, usize> = HashMap::new();
    let mut words = 0;

    // Слово — последовательность букв или цифр. Разделители могут
    // создавать пустые фрагменты, поэтому пропускаем их через filter.
    for word in text
        .split(|c: char| !c.is_alphanumeric())
        .filter(|s| !s.is_empty())
    {
        // to_lowercase создаёт String; entry забирает его во владение.
        // or_insert возвращает &mut к счётчику нового или известного слова.
        *counts.entry(word.to_lowercase()).or_insert(0) += 1;
        words += 1;
    }

    // into_iter переносит ключи из таблицы в вектор без клонирования.
    let mut frequent: Vec<_> = counts.into_iter().collect();
    // При равных частотах сравниваем слова, чтобы результат был повторяемым.
    frequent.sort_unstable_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
    frequent.truncate(5);

    Stats {
        lines: text.lines().count(),
        words,
        // len() вернул бы байты UTF-8, а не число значений char.
        characters: text.chars().count(),
        frequent,
    }
}

/// `?` передаёт ошибку вызывающей функции; при успехе возвращаются путь и итог.
fn run() -> Result<(String, Stats), String> {
    let mut args = env::args().skip(1);
    let path = args
        .next()
        .ok_or("Укажите путь к файлу: textmeter <файл.txt>")?;
    if args.next().is_some() {
        return Err("Передайте только один путь к файлу.".into());
    }

    let text =
        fs::read_to_string(&path).map_err(|err| format!("Не удалось прочитать «{path}»: {err}"))?;
    Ok((path, analyze(&text)))
}

fn main() -> ExitCode {
    // match разбирает оба варианта Result: успех и ожидаемую ошибку.
    match run() {
        Ok((path, stats)) => {
            println!("Файл: {path}");
            println!(
                "Строки: {}  |  Слова: {}  |  Символы: {}",
                stats.lines, stats.words, stats.characters
            );
            if stats.frequent.is_empty() {
                println!("Нет слов для подсчёта.");
            } else {
                println!("\nЧастые слова:");
                for (word, count) in stats.frequent {
                    println!("  {word:<12} {count}");
                }
            }
            ExitCode::SUCCESS
        }
        Err(message) => {
            eprintln!("Ошибка: {message}");
            ExitCode::FAILURE
        }
    }
}

#[cfg(test)]
mod tests {
    use super::analyze;

    #[test]
    fn merges_case_and_handles_unicode() {
        let stats = analyze("Rust, rust!\nПривет, ПРИВЕТ.");
        assert_eq!(stats.lines, 2);
        assert_eq!(stats.words, 4);
        assert_eq!(stats.characters, 27);
        assert_eq!(
            stats.frequent,
            vec![("rust".into(), 2), ("привет".into(), 2)]
        );
    }

    #[test]
    fn handles_empty_input() {
        let stats = analyze("");
        assert_eq!((stats.lines, stats.words, stats.characters), (0, 0, 0));
        assert!(stats.frequent.is_empty());
    }

    #[test]
    fn limits_results_and_breaks_ties_by_word() {
        let stats = analyze("e f d c b a a");
        let words: Vec<_> = stats
            .frequent
            .iter()
            .map(|(word, _)| word.as_str())
            .collect();
        assert_eq!(words, ["a", "b", "c", "d", "e"]);
    }
}
