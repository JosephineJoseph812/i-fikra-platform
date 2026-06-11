namespace Foundation.Application.Models
{
    /// <summary>
    /// Represents an error in the result pattern
    /// </summary>
    public class Error
    {
        public string Code { get; }
        public string Message { get; }

        public Error(string message) : this(null, message)
        {
        }

        public Error(string code, string message)
        {
            Code = code;
            Message = message;
        }

        public override string ToString() => Message;
    }
}